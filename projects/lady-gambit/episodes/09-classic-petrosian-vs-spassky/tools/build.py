"""Build the Lady Gambit episode from game.pgn, tools/lines.json and the Riva voice takes.

Run:  uv run --with chess python tools/build.py
Reads   game.pgn, tools/lines.json (text, plies, cues, fx, lead), assets/voice/lines/NN.wav + NN.words.json
Writes  index.html, compositions/{board,header,captions,endcard}.html, tools/timing.json
Copies  series fonts and chess sounds from ../../assets into assets/.

Timing: the voice is the clock and is never cut. A line's VO starts `lead` s after the previous line ends
(later only when its first move needs room); each ply in `cues` lands on its word (at least MIN_PLY after the
previous move), the other plies are spread between their neighbours, unnamed trailing plies get GAP each.
No move starts before the previous line's voice has finished (CLEAR), above all the hook.
"""
import difflib
import html
import json
import re
import shutil
import subprocess
from pathlib import Path

import chess
import chess.pgn

ROOT = Path(__file__).resolve().parent.parent
SERIES = ROOT.parent.parent
W, H = 1080, 1920
SQ = 100                      # square size
BX, BY = (W - 8 * SQ) // 2, (H - 8 * SQ) // 2   # board top-left, centred
CAP_Y = BY + 8 * SQ + 92                         # subtitles under the white name
MOVE = 0.5                    # piece travel time
END_HOLD = 2.8                # final position hold after the last line
GAP = 2.8                     # every move gets at least this long to be watched; the film's length follows
MIN_PLY = 1.0                 # a named move may follow the previous one this quickly (it lands on its word)
CLEAR = 0.6                   # no move starts until this long after the previous line's voice has ended

# piece set: "staunton" (built-in glyphs below) or a file name in ../../assets/pieces (piece-packager format);
# licences per set in assets/pieces/CREDITS.md
# per-episode settings live in tools/episode.json, so this file is copied unchanged from episode to episode:
#   {"theme": "rose", "piece_set": "kosal", "head": {"tag", "title", "end_tag", "end_line", "hook"}}
# head.tag (place · year) and head.title are optional (Bot Games show neither); the rubric is never shown.
# head.hook is the card over the board while line 1 plays; words in *stars* get the accent colour.
EP = json.loads((Path(__file__).resolve().parent / "episode.json").read_text(encoding="utf-8"))
PIECE_SET = __import__("os").environ.get("PIECE_SET", EP.get("piece_set", "kosal"))   # env override for comparisons
HEAD = EP["head"]

# the five themes from GAYA.md (ground / light / dark / highlight), plus the derived shades the board needs
THEMES = {
    "rose":     {"ground": "#3A2531", "ground2": "#4A2F3E", "frame": "#5A3B4B", "lab": "#B97F93", "light": "#FDEFF2",
                 "dark": "#EFB6C5", "hl": "#93C9A6", "ink": "#FBF3F5", "accent": "#F49AB4", "planline": "#5FA987"},
    "lavender": {"ground": "#2A2440", "ground2": "#383057", "frame": "#463D69", "lab": "#9285C2", "light": "#F2EEFB",
                 "dark": "#C6B8EA", "hl": "#F3B97A", "ink": "#F5F2FC", "accent": "#C9B6FF", "planline": "#DD8F45"},
    "peach":    {"ground": "#3A2A23", "ground2": "#4A372E", "frame": "#5A453A", "lab": "#B88A70", "light": "#FEF1E7",
                 "dark": "#F3C2A4", "hl": "#86C3B0", "ink": "#FDF5EF", "accent": "#F6B48E", "planline": "#4F9C86"},
    "mint":     {"ground": "#1E3A30", "ground2": "#284C3F", "frame": "#335B4C", "lab": "#6FA58C", "light": "#E9F6EE",
                 "dark": "#A9D8BC", "hl": "#F2A48C", "ink": "#EEF8F2", "accent": "#9FE0BC", "planline": "#E07F62"},
    "sky":      {"ground": "#1D2E40", "ground2": "#273E56", "frame": "#334E6A", "lab": "#6E94B8", "light": "#EAF4FC",
                 "dark": "#AACDEB", "hl": "#F4AE79", "ink": "#EEF5FC", "accent": "#9FCBF2", "planline": "#E0884A"},
}
THEME = {**THEMES[EP.get("theme", "rose")], "threat": "#E2506F", "trap": "#9A7BD0"}


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


# ---------- game ----------
game = chess.pgn.read_game(open(ROOT / "game.pgn", encoding="utf-8"))
board = game.board()
# names shown above/below the board come from the PGN headers
WHITE, BLACK = game.headers.get("White", "White"), game.headers.get("Black", "Black")
ids, pieces = {}, []
for sq in chess.SQUARES:
    p = board.piece_at(sq)
    if p:
        ids[sq] = len(pieces)
        pieces.append({"sym": p.symbol(), "sq": chess.square_name(sq)})
plies = []


def push(m, whatif=False):
    san = board.san(m)
    pid = ids[m.from_square]
    cap = None
    if board.is_capture(m):
        c = m.to_square + ((-8 if board.turn else 8) if board.is_en_passant(m) else 0)
        cap = ids.pop(c)
    rook = None
    if board.is_castling(m):
        kside = chess.square_file(m.to_square) == 6
        rf, rt = (m.to_square + 1, m.to_square - 1) if kside else (m.to_square - 2, m.to_square + 1)
        rid = ids.pop(rf)
        ids[rt] = rid
        rook = [rid, chess.square_name(rf), chess.square_name(rt)]
    if m.promotion:
        raise SystemExit("promotion not supported yet")
    del ids[m.from_square]
    ids[m.to_square] = pid
    board.push(m)
    kind = "castle" if rook else "check" if board.is_check() else "capture" if cap is not None else "move"
    king = chess.square_name(board.king(board.turn)) if board.is_check() else None
    plies.append({"pid": pid, "from": chess.square_name(m.from_square), "to": chess.square_name(m.to_square),
                  "cap": cap, "rook": rook, "san": san, "kind": kind, "king": king, "mate": board.is_checkmate(),
                  "wi": whatif})


for m in game.mainline_moves():
    push(m)
N_REAL = len(plies)

lines = json.loads((ROOT / "tools/lines.json").read_text(encoding="utf-8"))

# "what if the game went on": a line with "whatif" plays engine moves from the final position (after a
# resignation, so viewers see why the player gave up); a later line with "rewind" puts the real final
# position back. The PGN keeps only the real game.
real_end = {pid: chess.square_name(sq) for sq, pid in ids.items()}
for line in lines:
    for s in line.get("whatif", "").split():
        push(board.parse_san(s), whatif=True)
wi_end = {pid: chess.square_name(sq) for sq, pid in ids.items()}

# ---------- voice + timing ----------
vo_dir = ROOT / "assets/voice/lines"


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]).decode())


ply_t = {}
vo, words_all, arrows, keys, mate_t = [], [], [], [], None
wi_t = rewind_t = None
cursor, last_ply_t = 0.0, -GAP
for i, line in enumerate(lines, 1):
    wav = vo_dir / f"{i:02d}.wav"
    heard = json.loads((vo_dir / f"{i:02d}.words.json").read_text(encoding="utf-8"))
    d = dur(wav)

    # script words get the timing (relative to the take) of the heard words they align with
    script = line["text"].split()
    a, b = [norm(w) for w in script], [norm(w["w"]) for w in heard]
    tim = [None] * len(script)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            hw = heard[blk.b + k]
            tim[blk.a + k] = (hw["start"], hw["end"])
    known = [k for k, t in enumerate(tim) if t]
    for k in range(len(script)):
        if tim[k] is None:
            lo = max([j for j in known if j < k], default=None)
            hi = min([j for j in known if j > k], default=None)
            t0 = tim[lo][1] if lo is not None else 0
            t1 = tim[hi][0] if hi is not None else d
            span = (hi if hi is not None else len(script)) - (lo if lo is not None else -1)
            pos = k - (lo if lo is not None else -1)
            t = t0 + (t1 - t0) * pos / span
            tim[k] = (t, t + 0.15)

    def at(word, after=0):
        key = norm(word)
        for k in range(after, len(script)):
            if norm(script[k]) == key:
                return k
        raise SystemExit(f"line {i}: cue word {word!r} not in {line['text']!r}")

    # The board is the clock, the voice waits for it. The take is cut into phrases at punctuation; when a
    # named move needs more room (GAP per move), a pause is put in front of the phrase that names it, so
    # Riva never talks ahead of the board and no move ever plays under the previous line.
    # Riva's line is never cut: each named move lands on its word, even right after the previous move
    # (MIN_PLY apart at least). The slow overall tempo comes from the script (6-8 words per move); only
    # moves the line does not name get GAP each. Pauses only ever fall between lines, never inside one.
    p0, p1 = line["plies"]
    cues, after = [], 0
    for ply, word in line.get("cues", []):
        k = at(word, after)
        after = k
        cues.append((ply, tim[k][0] + 0.04))
    first_rel = cues[0][1] if cues else 0.3
    n_pre = (cues[0][0] - p0) if cues else 0
    start = cursor + line.get("lead", 0.15 if i == 1 else 0.35)
    if p0:   # unnamed moves before the first named one need their room, after the previous voice
        floor = max(cursor + CLEAR + MOVE, last_ply_t + MIN_PLY)
        start = max(start, floor + GAP * n_pre - first_rel)
    if line.get("rewind"):   # let "Checkmate!" finish, then slide the pieces back before the voice
        start = max(start, (mate_t or 0) + 2.9 + 1.0)
        rewind_t = start - 0.9
    if line.get("whatif") and wi_t is None:   # the badge shows from the first what-if line on
        wi_t = start
    if p0:
        prev_p, prev_t = p0 - 1, start + first_rel - GAP * (n_pre + 1) if n_pre else max(last_ply_t, -9)
        if not cues:
            prev_t = max(last_ply_t, cursor + CLEAR + MOVE - GAP, start + 0.3 - GAP)
        for ply, rel in cues:
            t = max(start + rel, prev_t + MIN_PLY * (ply - prev_p))
            for j in range(1, ply - prev_p):
                ply_t[prev_p + j] = prev_t + (t - prev_t) * j / (ply - prev_p)
            ply_t[ply], prev_p, prev_t = t, ply, t
        for p in range(prev_p + 1, p1 + 1):
            ply_t[p] = prev_t + GAP * (p - prev_p)
        last_ply_t = ply_t[p1]
    vo.append({"n": i, "seg": 0, "start": round(start, 3), "ms": 0, "dur": round(d, 3)})
    line_end = start + d
    lw = [{"w": w, "start": round(start + t[0], 3), "end": round(start + t[1], 3), "line": i} for w, t in zip(script, tim)]
    words_all.append(lw)

    for fx in line.get("fx", []):
        k = at(fx["at"])
        t = lw[k]["start"]
        until = lw[at(fx["until"], k)]["start"] if "until" in fx else max(line_end + 0.3, t + 1.4)
        if fx.get("mate"):
            mate_t = t
        elif "arrow" in fx:
            arrows.append({"from": fx["arrow"][0], "to": fx["arrow"][1], "kind": fx["kind"],
                           "t": round(t, 3), "u": round(until, 3)})
        elif "key" in fx:
            for s in fx["key"]:
                keys.append({"sq": s, "t": round(t, 3), "u": round(until, 3)})
    cursor = max(line_end, last_ply_t + 0.7 if p0 else 0)

missing = [p for p in range(1, len(plies) + 1) if p not in ply_t]
first_ply = min(ply_t.values()) - MOVE
if first_ply < vo[0]["start"] + vo[0]["dur"] + CLEAR:
    raise SystemExit(f"first move starts at {first_ply:.2f}s, before the hook has finished")
if missing:
    raise SystemExit(f"plies without a time: {missing}")
for p in range(2, len(plies) + 1):
    if ply_t[p] - ply_t[p - 1] < MIN_PLY - 0.01:
        print(f"warning: plies {p - 1}->{p} only {ply_t[p] - ply_t[p - 1]:.2f}s apart")
TOTAL = round(cursor + END_HOLD, 2)
END_T = cursor
HOOK_END = vo[0]["start"] + vo[0]["dur"] + 0.3
for p, m in enumerate(plies, 1):
    m["t"] = round(ply_t[p], 3)

# Arrows follow the board (user, 2026-11-05): an arrow shows only while its piece stands on the from-square,
# so one named before its move waits until that piece lands; it goes away as soon as a move touches either
# end, or when the next move starts (kept at least ARROW_MIN so it can be read), never later than its line.
ARROW_MIN = 1.6


def occupant(sq, tau):
    """pid standing on square `sq` at time tau (moves count from when they land)."""
    occ = {p["sq"]: k for k, p in enumerate(pieces)}
    for p, m in enumerate(plies, 1):
        if ply_t[p] > tau or (rewind_t is not None and ply_t[p] > rewind_t and m["wi"]):
            break
        occ.pop(m["from"], None)
        occ[m["to"]] = m["pid"]
        if m["rook"]:
            occ.pop(m["rook"][1], None)
            occ[m["rook"][2]] = m["rook"][0]
    return occ.get(sq)


for a in arrows:
    if occupant(a["from"], a["t"]) is None:
        land = [ply_t[p] for p, m in enumerate(plies, 1) if m["to"] == a["from"] and a["t"] < ply_t[p] < a["u"]]
        if land:
            a["t"] = round(land[0] + 0.1, 3)
        else:
            print(f"warning: arrow {a['from']}->{a['to']} at {a['t']}s starts from an empty square")
    later = [(ply_t[p] - MOVE, m) for p, m in enumerate(plies, 1) if ply_t[p] - MOVE > a["t"] + 0.05]
    end = a["u"]
    for start_t, m in later:
        sqs = {m["from"], m["to"]} | ({m["rook"][1], m["rook"][2]} if m["rook"] else set())
        if a["from"] in sqs or a["to"] in sqs:
            end = min(end, start_t)
            break
    touch = end   # a move touching either end always ends the arrow, even before ARROW_MIN
    if later:
        end = min(end, max(later[0][0], a["t"] + ARROW_MIN))
    a["u"] = round(min(max(end, a["t"] + ARROW_MIN), touch if touch < a["u"] else 9e9), 3)

# ---------- assets ----------
for sub in ("fonts", "sfx"):
    (ROOT / "assets" / sub).mkdir(parents=True, exist_ok=True)
    for f in (SERIES / "assets" / sub).iterdir():
        if f.is_file() and not f.name.startswith("."):
            shutil.copy2(f, ROOT / "assets" / sub / f.name)
shutil.copy2(SERIES.parent.parent / "library/sfx/impact-bass-1.mp3", ROOT / "assets/sfx/impact.mp3")

FONTS = "\n".join(
    f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('assets/fonts/{f}') format('woff2')}}"
    for fam, w, f in [("Bitter", 400, "bitter-400.woff2"), ("Bitter", 700, "bitter-700.woff2"),
                      ("Work Sans", 400, "work-sans-400.woff2"), ("Work Sans", 600, "work-sans-600.woff2"),
                      ("DM Mono", 500, "dm-mono-500.woff2")])
VARS = ";".join(f"--{k}:{v}" for k, v in THEME.items())

# ---------- pieces (original Staunton-style set from the video-catur-reels skill) ----------
FOOT = '<path d="M24 90 Q24 82 30 82 H70 Q76 82 76 90 Z"/>'
BASE = '<path d="M30 82 Q30 74 38 73 H62 Q70 74 70 82 Z"/>' + FOOT
GLYPH = {
    # pawn "beaded" (variant E): own smaller base (foot 28.8-71.2 vs 24-76) and head top at y=22 (rook, the
    # lowest officer, tops at 16); foot bottom stays at y=90 like every other piece so the bottom gap is identical
    "p": '<path d="M44.1 55.8 C45.3 62.9 44.7 68.8 40.6 74.7 H59.4 C55.3 68.8 54.7 62.9 55.9 55.8 Z"/>'
         '<circle cx="50" cy="33.4" r="11.2"/><ellipse cx="50" cy="53.4" rx="7.1" ry="3.5"/>'
         '<rect x="37" y="44.6" width="26" height="5.3" rx="2.65"/><path class="ln" d="M43.5 30.4 A7.1 7.1 0 0 1 48.8 25.7"/>'
         '<path d="M33.5 82.9 Q33.5 75.8 40.6 74.7 H59.4 Q66.5 75.8 66.5 82.9 Z"/><path d="M28.8 90 Q28.8 82.9 34.7 82.9 H65.3 Q71.2 82.9 71.2 90 Z"/>'
         '<path class="ln" d="M37.6 79.4 H62.4"/>',
    "r": '<path d="M37 41 H63 L61 70 H39 Z"/><path d="M29 16 H38 V23 H45.5 V16 H54.5 V23 H62 V16 H71 V33 L65 41 H35 L29 33 Z"/><rect x="33" y="68" width="34" height="7" rx="3"/>' + BASE,
    "n": '<path d="M35 74 C33 64 37 57 45 51 C39 51 33 53 27 58 C22 56 20 50 23 46 L40 29 C41 22 44 16 49 12 L53 20 C67 22 76 36 75 53 C75 62 71 69 69 74 Z"/><circle class="ink" cx="46" cy="31" r="2.6"/><path class="ln" d="M57 23 C66 32 69 45 67 62"/><rect x="33" y="70" width="38" height="6" rx="3"/>' + BASE,
    "b": '<path d="M42 63 H58 L61 72 H39 Z"/><rect x="36" y="56" width="28" height="8" rx="4"/><path d="M50 18 C65 27 68 44 61 56 H39 C32 44 35 27 50 18 Z"/><path class="ln" d="M55 30 L47 41"/><circle cx="50" cy="13" r="5.5"/>' + BASE,
    # queen "tiara" (variant B, enlarged): scalloped tiara with three jewels, bead under the band; tiara spans
    # 24-76 like the base, top jewel ends at y=4.7 (with stroke), just below the king's cross at 3.4
    "q": '<path d="M39.6 69.7 C40.7 62.2 43 58 42.5 53.7 H57.5 C57 58 59.3 62.2 60.4 69.7 Z"/>'
         '<path d="M28 24.8 C32.6 33.3 34.9 39.8 36.1 45.1 H63.9 C65.1 39.8 67.4 33.3 72 24.8 C65.1 30.1 60.4 31.2 57 26.9 '
         'C54.6 22.6 52.3 20.5 50 18.4 C47.7 20.5 45.4 22.6 43 26.9 C39.6 31.2 34.9 30.1 28 24.8 Z"/>'
         '<circle cx="28" cy="22.1" r="3.9"/><circle cx="72" cy="22.1" r="3.9"/><circle cx="50" cy="11.9" r="5.6"/>'
         '<ellipse cx="50" cy="53.7" rx="9.3" ry="3.4"/><rect x="32.6" y="44" width="34.8" height="6.4" rx="3.2"/>'
         '<rect x="31.4" y="67.6" width="37.1" height="6.4" rx="3.2"/><path class="ln" d="M45.9 10.9 A4.3 4.3 0 0 1 49.4 7.9"/>' + BASE,
    "k": '<path d="M38 66 H62 L65 74 H35 Z"/><path d="M50 30 C58 22 74 24 74 38 C74 47 67 53 63 58 H37 C33 53 26 47 26 38 C26 24 42 22 50 30 Z"/><path class="ln" d="M50 30 V57"/><rect x="34" y="57" width="32" height="9" rx="4"/><path d="M46.5 5 H53.5 V11 H59 V17.5 H53.5 V27 H46.5 V17.5 H41 V11 H46.5 Z"/>' + BASE,
}


# Piece frame: every foot ends at y=90 (+1.6 stroke = 91.6). This 109-unit box puts that line exactly
# 10% of a square above the lower edge for all pieces, and leaves ~9% above the king's cross (top 3.4).
PIECE_VB = "-4.5 -6.5 109 109"


def xy(s):
    return chess.square_file(chess.parse_square(s)) * SQ, (7 - chess.square_rank(chess.parse_square(s))) * SQ


def center(s):
    x, y = xy(s)
    return x + SQ / 2, y + SQ / 2


# ---------- board composition ----------
sq_html = []
for r in range(8):
    for f in range(8):
        sq_html.append(f'<div class="sq {"d" if (r + f) % 2 else "l"}" style="left:{f * SQ}px;top:{r * SQ}px"></div>')
for i in range(8):
    sq_html.append(f'<span class="lab" data-layout-ignore style="left:{i * SQ + SQ - 17}px;top:{8 * SQ - 24}px">{"abcdefgh"[i]}</span>')
    sq_html.append(f'<span class="lab" data-layout-ignore style="left:5px;top:{i * SQ + 3}px">{8 - i}</span>')
def pid_of(sym):
    return ("w" if sym.isupper() else "b") + sym.lower()


if PIECE_SET == "staunton":
    piece_defs = ""
    piece_html = "\n".join(
        f'<div id="pc{k}" class="pc st {"pw" if p["sym"].isupper() else "pb"}"><svg viewBox="{PIECE_VB}">{GLYPH[p["sym"].lower()]}</svg></div>'
        for k, p in enumerate(pieces))
else:
    # piece-packager file: one <g id="wk"> ... per piece, each fitted to a 40x40 box. Every piece is drawn once
    # in a hidden <defs> (ids prefixed ps-) and placed with <use>, so gradient ids inside stay unique.
    src = (SERIES / "assets" / "pieces" / f"{PIECE_SET}.svg").read_text(encoding="utf-8")
    body = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", src, flags=re.S)
    body = re.sub(r'<g id="([wb][kqrbnp])"', r'<g id="ps-\1"', body)
    # some sets (chicago) colour paths through <style> blocks; inline those rules as style="" so nothing
    # depends on stylesheet handling inside the composition, then drop the blocks and empty titles
    rules = {m[0]: m[1].strip() for m in re.findall(r"\.([\w-]+)\s*\{([^}]*)\}", " ".join(re.findall(r"<style[^>]*>(.*?)</style>", body, re.S)))}
    body = re.sub(r'class="([^"]*)"', lambda m: f'style="{";".join(rules.get(c, "") for c in m[1].split()).strip(";")}"', body)
    body = re.sub(r"<style[^>]*>.*?</style>|<title\s*/>|<title>.*?</title>|<defs>\s*</defs>", "", body, flags=re.S)
    piece_defs = f'<svg width="0" height="0" style="position:absolute"><defs>{body}</defs></svg>'
    piece_html = "\n".join(
        f'<div id="pc{k}" class="pc"><svg viewBox="-1.5 -1.5 43 43"><use href="#ps-{pid_of(p["sym"])}"/></svg></div>'
        for k, p in enumerate(pieces))
arrow_html = []
for k, a in enumerate(arrows):
    (x1, y1), (x2, y2) = center(a["from"]), center(a["to"])
    dash = ' stroke-dasharray="20 14"' if a["kind"] != "threat" else ""
    # a knight's attack is drawn as an L (long leg first, then the short one), like the knight actually moves
    fdx = abs(ord(a["from"][0]) - ord(a["to"][0]))
    fdy = abs(int(a["from"][1]) - int(a["to"][1]))
    knight = sorted((fdx, fdy)) == [1, 2]
    pts = [(x1, y1), (x2, y1) if fdx > fdy else (x1, y2), (x2, y2)] if knight else [(x1, y1), (x2, y2)]
    (ax, ay), (bx, by) = pts[0], pts[1]
    ln0 = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
    pts[0] = (ax + (bx - ax) / ln0 * 22, ay + (by - ay) / ln0 * 22)
    (cx, cy) = pts[-2]
    dx, dy = x2 - cx, y2 - cy
    ln = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / ln, dy / ln
    x2e, y2e = x2 - ux * 30, y2 - uy * 30
    pts[-1] = (x2e, y2e)
    pl = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    arrow_html.append(
        f'<g id="ar{k}" class="ar ar-{a["kind"]}"><polyline points="{pl}" fill="none" '
        f'stroke-width="15" stroke-linecap="round" stroke-linejoin="round"{dash}/>'
        f'<polygon points="{x2 - ux * 2:.1f},{y2 - uy * 2:.1f} {x2e - uy * 22 - ux * 4:.1f},{y2e + ux * 22 - uy * 4:.1f} '
        f'{x2e + uy * 22 - ux * 4:.1f},{y2e - ux * 22 - uy * 4:.1f}"/></g>')
key_html = "\n".join(
    f'<div id="ky{k}" class="ky" style="left:{xy(s["sq"])[0]}px;top:{xy(s["sq"])[1]}px"></div>' for k, s in enumerate(keys))
spark_html = "\n".join(f'<i id="sp{k}" class="sp"></i>' for k in range(10))

data = {"pieces": [p["sq"] for p in pieces], "plies": plies, "arrows": arrows, "keys": keys,
        "mate": mate_t, "sq": SQ, "move": MOVE,
        "loser_king": ids.get(board.king(board.turn)) if board.is_checkmate() else None,
        "wi": round(wi_t, 3) if wi_t is not None else None,
        "rw": {"t": round(rewind_t, 3), "real": real_end, "end": wi_end} if rewind_t is not None else None}
if (wi_t is None) != (rewind_t is None):
    raise SystemExit("a whatif line needs a later rewind line (and the other way round)")

board_html = f"""<template>
  <style>
    {FONTS}
    #root {{ position:absolute; inset:0; {VARS}; font-family:'Work Sans', sans-serif }}
    #board-ground {{ position:absolute; inset:0; background:radial-gradient(120% 60% at 50% 50%, var(--ground2) 0%, var(--ground) 70%) }}
    #bd {{ position:absolute; left:{BX}px; top:{BY}px; width:{8 * SQ}px; height:{8 * SQ}px; border-radius:6px;
      box-shadow:0 0 0 12px var(--frame), 0 30px 60px rgba(0,0,0,.35) }}
    .sq, .hl, .ky, .pc, .chk {{ position:absolute; left:0; top:0; width:{SQ}px; height:{SQ}px }}
    .l {{ background:var(--light) }} .d {{ background:var(--dark) }}
    .lab {{ position:absolute; font:500 16px 'DM Mono', monospace; color:var(--lab) }}
    .hl {{ background:color-mix(in srgb, var(--hl) 60%, transparent); opacity:0 }}
    .ky {{ border-radius:14px; box-shadow:inset 0 0 0 6px var(--hl), 0 0 26px 6px color-mix(in srgb, var(--hl) 70%, transparent); opacity:0 }}
    .chk {{ border-radius:50%; box-shadow:inset 0 0 0 7px var(--threat), 0 0 30px 6px color-mix(in srgb, var(--threat) 60%, transparent); opacity:0 }}
    .pc svg {{ width:100%; height:100%; overflow:visible }}
    .st.pw * {{ fill:#FBF6EE; stroke:#3A2531; stroke-width:3.2; stroke-linejoin:round; stroke-linecap:round }}
    .st.pb * {{ fill:#5B4A52; stroke:#22161C; stroke-width:3.2; stroke-linejoin:round; stroke-linecap:round }}
    .st .ln {{ fill:none }} .st.pb .ln {{ stroke:#E9D7DE; stroke-width:2.4 }}
    .st.pw .ink {{ fill:#3A2531; stroke:none }} .st.pb .ink {{ fill:#FBF6EE; stroke:none }}
    #rip {{ position:absolute; left:0; top:0; width:{SQ}px; height:{SQ}px; border-radius:50%; border:5px solid #fff; opacity:0 }}
    .sp {{ position:absolute; left:0; top:0; width:14px; height:14px; border-radius:50%; background:var(--accent); opacity:0; z-index:6 }}
    /* paint order: squares < pieces (1, 5 while moving) < sparks < arrows < dim < Checkmate! */
    #arrows {{ position:absolute; left:0; top:0; width:{8 * SQ}px; height:{8 * SQ}px; overflow:visible; z-index:10 }}
    .ar {{ opacity:0 }}
    .ar-threat line, .ar-threat polyline {{ stroke:var(--threat) }} .ar-threat polygon {{ fill:var(--threat) }}
    .ar-plan line, .ar-plan polyline {{ stroke:var(--planline) }} .ar-plan polygon {{ fill:var(--planline) }}
    .ar-trap line, .ar-trap polyline {{ stroke:var(--trap) }} .ar-trap polygon {{ fill:var(--trap) }}
    .who {{ position:absolute; left:{BX}px; margin:0; display:flex; align-items:center; gap:14px; font-size:34px; font-weight:600; color:var(--ink) }}
    .dot {{ width:24px; height:24px; border-radius:7px; border:2px solid var(--ink) }}
    #who-b {{ top:{BY - 58}px }} #who-w {{ top:{BY + 8 * SQ + 18}px }}
    #who-b .dot {{ background:#5B4A52 }} #who-w .dot {{ background:#FBF6EE }}
    #dim {{ position:absolute; inset:0; background:color-mix(in srgb, var(--ground) 55%, transparent); opacity:0; z-index:20 }}
    #mate {{ position:absolute; left:0; width:{8 * SQ}px; top:{4 * SQ - 70}px; text-align:center;
      font:700 118px 'Bitter', serif; color:var(--accent); letter-spacing:-.02em;
      text-shadow:0 6px 0 var(--ground), 0 0 40px color-mix(in srgb, var(--accent) 60%, transparent); opacity:0; z-index:21 }}
  </style>
  <div id="root" data-composition-id="board" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
    <div id="board-ground"></div>
    <p id="who-b" class="who"><i class="dot"></i><span>{html.escape(BLACK)}</span></p>
    <p id="who-w" class="who"><i class="dot"></i><span>{html.escape(WHITE)}</span></p>
    <div id="bd" data-layout-allow-overflow>
      {"".join(sq_html)}
      <div id="hl-a" class="hl"></div><div id="hl-b" class="hl"></div>
      {key_html}
      <div id="chk" class="chk"></div>
      <div id="rip"></div>
      {piece_defs}
      {piece_html}
      {spark_html}
      <svg id="arrows" viewBox="0 0 {8 * SQ} {8 * SQ}">{"".join(arrow_html)}</svg>
      <div id="dim"></div>
      <div id="mate">Checkmate!</div>
    </div>
  </div>
  <script>
    const D = {json.dumps(data, separators=(",", ":"))};
    const SQ = D.sq, F = "abcdefgh";
    const xy = s => [F.indexOf(s[0]) * SQ, (8 - +s[1]) * SQ];
    const tl = gsap.timeline({{ paused: true }});
    const pc = i => "#pc" + i;
    D.pieces.forEach((s, i) => {{ const [x, y] = xy(s); tl.set(pc(i), {{ x, y, opacity: 1, scale: 1 }}, 0); }});
    tl.set(["#hl-a", "#hl-b", "#chk", "#rip", ".sp", ".ar", ".ky", "#dim", "#mate"], {{ opacity: 0 }}, 0);
    tl.set("#who-w", {{ opacity: 1 }}, 0); tl.set("#who-b", {{ opacity: 0.45 }}, 0);
    const pos = D.pieces.slice();
    D.plies.forEach((m, k) => {{
      const t0 = m.t - D.move, [x0, y0] = xy(m.from), [x1, y1] = xy(m.to);
      tl.fromTo(pc(m.pid), {{ x: x0, y: y0 }}, {{ x: x1, y: y1, duration: D.move, ease: "power2.inOut", immediateRender: false }}, t0);
      tl.fromTo(pc(m.pid), {{ scale: 1 }}, {{ scale: 1.16, duration: D.move / 2, yoyo: true, repeat: 1, ease: "sine.out", immediateRender: false }}, t0);
      tl.set(pc(m.pid), {{ zIndex: 5 }}, t0); tl.set(pc(m.pid), {{ zIndex: 1 }}, m.t);
      if (m.rook) {{ const [a, b] = [xy(m.rook[1]), xy(m.rook[2])];
        tl.fromTo(pc(m.rook[0]), {{ x: a[0], y: a[1] }}, {{ x: b[0], y: b[1], duration: D.move, ease: "power2.inOut", immediateRender: false }}, t0); }}
      if (m.cap !== null) {{
        tl.fromTo(pc(m.cap), {{ opacity: 1, scale: 1 }}, {{ opacity: 0, scale: 0.55, duration: 0.22, ease: "power2.in", immediateRender: false }}, m.t - 0.06);
        for (let s = 0; s < 10; s++) {{
          const a = s / 10 * Math.PI * 2 + k, r = 58 + (s * 37 % 30);
          tl.fromTo("#sp" + s, {{ x: x1 + SQ / 2 - 7, y: y1 + SQ / 2 - 7, opacity: 1, scale: 1 }},
            {{ x: x1 + SQ / 2 - 7 + Math.cos(a) * r, y: y1 + SQ / 2 - 7 + Math.sin(a) * r, opacity: 0, scale: 0.3, duration: 0.55, ease: "power3.out", immediateRender: false }}, m.t);
        }}
      }}
      tl.set("#rip", {{ x: x1, y: y1 }}, m.t);
      tl.fromTo("#rip", {{ scale: 0.6, opacity: 0.8 }}, {{ scale: 1.5, opacity: 0, duration: 0.5, ease: "power2.out", immediateRender: false }}, m.t);
      tl.set("#hl-a", {{ x: x0, y: y0 }}, m.t); tl.set("#hl-b", {{ x: x1, y: y1 }}, m.t);
      tl.fromTo(["#hl-a", "#hl-b"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, immediateRender: false }}, m.t);
      if (m.king) {{ const [kx, ky] = xy(m.king);
        tl.set("#chk", {{ x: kx, y: ky }}, m.t);
        tl.fromTo("#chk", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, m.t);
      }} else tl.set("#chk", {{ opacity: 0 }}, m.t);
      const side = (k + 1) % 2;  // 1 = black to move
      tl.to(side ? "#who-b" : "#who-w", {{ opacity: 1, duration: 0.25 }}, m.t);
      tl.to(side ? "#who-w" : "#who-b", {{ opacity: 0.45, duration: 0.25 }}, m.t);
    }});
    D.arrows.forEach((a, i) => {{
      tl.fromTo("#ar" + i, {{ opacity: 0 }}, {{ opacity: 0.92, duration: 0.25, immediateRender: false }}, a.t);
      tl.to("#ar" + i, {{ opacity: 0, duration: 0.25 }}, a.u);
    }});
    D.keys.forEach((s, i) => {{
      tl.fromTo("#ky" + i, {{ opacity: 0, scale: 1.25 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, s.t);
      tl.to("#ky" + i, {{ opacity: 0, duration: 0.25 }}, s.u);
    }});
    if (D.mate !== null) {{
      tl.fromTo("#dim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, D.mate);
      tl.fromTo("#mate", {{ opacity: 0, scale: 0.4, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: -4, duration: 0.45, ease: "back.out(2.2)", immediateRender: false }}, D.mate);
      if (D.loser_king !== null) tl.fromTo(pc(D.loser_king), {{ rotation: 0 }}, {{ rotation: 12, duration: 0.07, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }}, D.mate + 0.05);
      tl.to("#mate", {{ opacity: 0, scale: 1.1, duration: 0.35 }}, D.mate + 2.4);
      tl.to("#dim", {{ opacity: 0, duration: 0.35 }}, D.mate + 2.4);
    }}
    if (D.rw) {{
      // every piece slides back to the real final position (the what-if badge lives in the header)
      Object.entries(D.rw.real).forEach(([i, s]) => {{
        const e = D.rw.end[i], [x1, y1] = xy(s), [x0, y0] = xy(e || s);
        tl.fromTo(pc(i), {{ x: x0, y: y0, opacity: e ? 1 : 0, scale: e ? 1 : 0.55 }},
          {{ x: x1, y: y1, opacity: 1, scale: 1, duration: 0.6, ease: "power2.inOut", immediateRender: false }}, D.rw.t);
      }});
      tl.to(["#hl-a", "#hl-b", "#chk"], {{ opacity: 0, duration: 0.2 }}, D.rw.t);
      tl.to("#who-b", {{ opacity: 1, duration: 0.25 }}, D.rw.t); tl.to("#who-w", {{ opacity: 0.45, duration: 0.25 }}, D.rw.t);
    }}
    tl.set({{}}, {{}}, {TOTAL});
    window.__timelines["board"] = tl;
  </script>
</template>
"""

# ---------- header ----------
# tag (place · year) and title are optional: Bot Games show neither
header_items = "\n    ".join(
    [f'<p id="hd-tag" class="clip" data-start="0" data-duration="{TOTAL}">{html.escape(HEAD["tag"])}</p>'] * bool(HEAD.get("tag"))
    + [f'<h1 id="hd-title" class="clip" data-start="0" data-duration="{TOTAL}">{html.escape(HEAD["title"])}</h1>'] * bool(HEAD.get("title")))
# what-if badge: swaps in for the place/year tag while the continuation plays, so it never meets a long name
loser = "BLACK" if game.headers.get("Result") == "1-0" else "WHITE"
wi_html = f'<p id="wi">IF {loser} PLAYED ON</p>' if wi_t is not None else ""
wi_js = (f'tl.set("#wi", {{ opacity: 0 }}, 0);'
         f'tl.to("#hd-tag", {{ opacity: 0, duration: 0.25 }}, {wi_t:.3f});'
         f'tl.fromTo("#wi", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.35, immediateRender: false }}, {wi_t:.3f});'
         f'tl.to("#wi", {{ opacity: 0, duration: 0.3 }}, {rewind_t:.3f});'
         f'tl.to("#hd-tag", {{ opacity: 1, duration: 0.3 }}, {rewind_t + 0.3:.3f});') if wi_t is not None else ""
header_html = f"""<template>
  <style>
    {FONTS}
    #root {{ position:absolute; inset:0; {VARS} }}
    #hd-tag {{ position:absolute; left:0; right:0; top:{BY - 206}px; text-align:center; margin:0;
      font:500 28px 'DM Mono', monospace; letter-spacing:.14em; color:var(--accent) }}
    #wi {{ position:absolute; left:0; right:0; top:{BY - 214}px; margin:0 auto; width:max-content; padding:6px 20px;
      border-radius:999px; background:var(--trap); color:#FFFFFF; font:600 28px 'Work Sans', sans-serif;
      letter-spacing:.08em; opacity:0 }}
    #hd-title {{ position:absolute; left:0; right:0; top:{BY - 168}px; text-align:center; margin:0;
      font:700 68px/1.1 'Bitter', serif; color:var(--ink); letter-spacing:-.01em }}
  </style>
  <div id="root" data-composition-id="header" data-width="{W}" data-height="{H}">
    {header_items}
    {wi_html}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {wi_js}
    tl.set({{}}, {{}}, {TOTAL});
    window.__timelines["header"] = tl;
  </script>
</template>
"""

# ---------- captions: groups of up to 4 words, broken at punctuation ----------
groups = []
for lw in words_all[1:]:
    cur = []
    for w in lw:
        cur.append(w)
        if len(cur) == 4 or re.search(r"[.,!?:]$|\.\.\.$", w["w"]):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
cap_html, cap_js = [], []
for g, ws in enumerate(groups):
    nxt = groups[g + 1][0]["start"] if g + 1 < len(groups) and groups[g + 1][0]["line"] == ws[0]["line"] else ws[-1]["end"] + 0.3
    s = ws[0]["start"] - 0.05
    e = max(nxt - 0.08, s + 0.2)
    spans = " ".join(f'<span id="cw{g}-{k}">{html.escape(w["w"])}</span>' for k, w in enumerate(ws))
    cap_html.append(f'<p id="cg{g}" class="clip cg" data-start="{s:.3f}" data-duration="{e - s:.3f}">{spans}</p>')
    for k, w in enumerate(ws):
        cap_js.append(f'tl.fromTo("#cw{g}-{k}", {{color:"{THEME["ink"]}"}}, {{color:"{THEME["accent"]}", duration:0.08, immediateRender:false}}, {max(w["start"], 0.001):.3f});')
captions_html = f"""<template>
  <style>
    {FONTS}
    #root {{ position:absolute; inset:0; {VARS} }}
    .cg {{ position:absolute; left:90px; right:90px; top:{CAP_Y}px; margin:0; text-align:center;
      font:600 50px/1.18 'Work Sans', sans-serif; color:var(--ink); text-shadow:0 3px 0 rgba(0,0,0,.25) }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-caption-zone>
    {chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join(cap_js)}
    tl.set({{}}, {{}}, {TOTAL});
    window.__timelines["captions"] = tl;
  </script>
</template>
"""

# ---------- end card ----------
end_dur = TOTAL - END_T
endcard_html = f"""<template>
  <style>
    {FONTS}
    #root {{ position:absolute; inset:0; {VARS} }}
    #ec-box {{ position:absolute; left:90px; right:90px; top:{CAP_Y - 8}px; text-align:center }}
    #ec-tag {{ margin:0; font:500 28px 'DM Mono', monospace; letter-spacing:.14em; color:var(--accent) }}
    #ec-line {{ margin:4px 0 0; font:700 42px 'Bitter', serif; color:var(--ink) }}
  </style>
  <div id="root" data-composition-id="endcard" data-width="{W}" data-height="{H}" data-layout-allow-caption-zone>
    <div id="ec-box"><p id="ec-tag">{html.escape(HEAD["end_tag"])}</p><p id="ec-line">{html.escape(HEAD["end_line"])}</p></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#ec-box", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 0.1);
    tl.set({{}}, {{}}, {end_dur:.3f});
    window.__timelines["endcard"] = tl;
  </script>
</template>
"""

# ---------- hook card ----------
# one span per word, lit when Riva says it (same tokens as line 1)
hook_tokens = re.findall(r"\*[^*]+\*|\S+", HEAD["hook"])
hook_spans, hook_js, wi = [], [], 0
for tok in hook_tokens:
    acc = tok.startswith("*")
    for w in tok.strip("*").split():
        t = words_all[0][wi]["start"]
        cls = ' class="acc"' if acc else ""
        hook_spans.append(f'<span id="hw{wi}"{cls}>{html.escape(w)}</span>')
        hook_js.append(f'tl.fromTo("#hw{wi}", {{opacity:0.6}}, {{opacity:1, duration:0.12, immediateRender:false}}, {t:.3f});')
        wi += 1
assert wi == len(words_all[0]), "hook text must have the same words as line 1"
hook_words = " ".join(hook_spans)
hook_html = f"""<template>
  <style>
    {FONTS}
    #root {{ position:absolute; inset:0; {VARS} }}
    #hk-back {{ position:absolute; left:{BX}px; top:{BY}px; width:{8 * SQ}px; height:{8 * SQ}px; border-radius:6px;
      background:color-mix(in srgb, var(--ground) 82%, transparent) }}
    #hk-text {{ position:absolute; left:{BX + 56}px; width:{8 * SQ - 112}px; top:{BY + 112}px; margin:0;
      font:700 70px/1.12 'Bitter', serif; color:var(--ink); letter-spacing:-.01em }}
    #hk-text .acc {{ color:var(--accent) }}
  </style>
  <div id="root" data-composition-id="hook" data-width="{W}" data-height="{H}">
    <div id="hk-back"></div>
    <p id="hk-text">{hook_words}</p>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.set("#hk-text span", {{ opacity: 0.6 }}, 0);
    {chr(10).join(hook_js)}
    tl.to(["#hk-back", "#hk-text"], {{ opacity: 0, duration: 0.35, ease: "power2.in" }}, {HOOK_END - 0.35:.3f});
    window.__timelines["hook"] = tl;
  </script>
</template>
"""

# ---------- root ----------
SFX = {"move": "move-self.mp3", "capture": "capture.mp3", "check": "move-check.mp3", "castle": "castle.mp3"}
audio = [f'<audio id="vo{v["n"]:02d}" class="clip" src="assets/voice/lines/{v["n"]:02d}.wav" data-start="{v["start"]:.3f}" '
         f'data-duration="{v["dur"]:.3f}" data-track-index="5" data-volume="1"></audio>' for v in vo]
sfx_len = {f: dur(ROOT / "assets/sfx" / f) for f in set(SFX.values()) | {"impact.mp3"}}
# alternate two lanes so back-to-back moves never overlap on one track
audio += [f'<audio id="sx{p:02d}" class="clip" src="assets/sfx/{SFX[m["kind"]]}" data-start="{m["t"] + 0.03:.3f}" '
          f'data-duration="{sfx_len[SFX[m["kind"]]]:.3f}" data-track-index="{6 + p % 2}" data-volume="0.55"></audio>'
          for p, m in enumerate(plies, 1)]
if mate_t:
    audio.append(f'<audio id="sx-mate" class="clip" src="assets/sfx/impact.mp3" data-start="{mate_t:.3f}" '
                 f'data-duration="{sfx_len["impact.mp3"]:.3f}" data-track-index="8" data-volume="0.7"></audio>')

index_html = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box }}
      html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:{THEME["ground"]} }}
      #root {{ position:relative; width:100%; height:100% }}
    </style>
  </head>
  <body>
    <!-- generated by tools/build.py: edit lines.json / build.py and rebuild -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="board" data-composition-id="board" data-composition-src="compositions/board.html" data-start="0" data-duration="{TOTAL}"
           data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>
      <div id="header" data-composition-id="header" data-composition-src="compositions/header.html" data-start="0" data-duration="{TOTAL}"
           data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{TOTAL}"
           data-track-index="3" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:3"></div>
      <div id="hook" data-composition-id="hook" data-composition-src="compositions/hook.html" data-start="0" data-duration="{HOOK_END:.3f}"
           data-track-index="4" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:3"></div>
      <div id="endcard" data-composition-id="endcard" data-composition-src="compositions/endcard.html" data-start="{END_T:.3f}" data-duration="{end_dur:.3f}"
           data-track-index="9" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:4"></div>
      {chr(10).join("      " + a for a in audio).lstrip()}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

(ROOT / "compositions").mkdir(exist_ok=True)
(ROOT / "compositions/board.html").write_text(board_html, encoding="utf-8")
(ROOT / "compositions/header.html").write_text(header_html, encoding="utf-8")
(ROOT / "compositions/captions.html").write_text(captions_html, encoding="utf-8")
(ROOT / "compositions/endcard.html").write_text(endcard_html, encoding="utf-8")
(ROOT / "compositions/hook.html").write_text(hook_html, encoding="utf-8")
(ROOT / "index.html").write_text(index_html, encoding="utf-8")
(ROOT / "tools/timing.json").write_text(json.dumps(
    {"total": TOTAL, "vo": vo, "plies": [{k: m[k] for k in ("san", "kind", "t")} for m in plies],
     "arrows": arrows, "keys": keys, "mate": mate_t}, indent=1), encoding="utf-8")
print(f"built: {TOTAL}s, {len(plies)} plies, {len(arrows)} arrows, {len(groups)} caption groups")
