"""Rebuild games.csv (every Lady Gambit game already made) and stop duplicates.

Run from projects/lady-gambit:
    uv run --with chess python tools/games_csv.py            # rebuild games.csv from episodes/*/game.pgn
    uv run --with chess python tools/games_csv.py NEW.pgn    # check a candidate game before making an episode

A game counts as a duplicate when its move list is identical (moves_sha1), or when it has the same players
(surnames) and year: the same historic/recent game, maybe from a PGN with different notation.
Hand-written columns (status, piece_set, theme, notes, video, made) are kept from the existing CSV.
Rows with source other than "vidium" (e.g. games made earlier in Cowork with the video-catur-reels skill,
whose PGN was not kept) have no episode folder; they are kept as written and still count for duplicates.
"""
import csv
import hashlib
import re
import sys
from pathlib import Path

import chess.pgn

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "games.csv"
RUBRIC = {"classic": "Classic Games", "recent": "Recent Games", "bot": "Bot Games"}
COLS = ["no", "rubric", "source", "episode", "title", "white", "black", "event", "site", "date", "result", "eco",
        "opening", "plies", "moves", "moves_sha1", "final_fen", "piece_set", "theme", "status", "made", "video", "notes"]
KEEP = ["title", "piece_set", "theme", "status", "made", "video", "notes"]


def info(pgn_path):
    g = chess.pgn.read_game(open(pgn_path, encoding="utf-8"))
    b = g.board()
    sans = []
    for m in g.mainline_moves():
        sans.append(b.san(m))
        b.push(m)
    moves = " ".join(sans)
    h = g.headers
    return {"white": h.get("White", ""), "black": h.get("Black", ""), "event": h.get("Event", ""),
            "site": h.get("Site", ""), "date": h.get("Date", ""), "result": h.get("Result", ""),
            "eco": h.get("ECO", ""), "opening": h.get("Opening", ""), "plies": len(sans), "moves": moves,
            "moves_sha1": hashlib.sha1(moves.encode()).hexdigest()[:12], "final_fen": b.fen()}


def label(r):
    return r["episode"] or f'{r["no"]} {r["title"]} ({r["source"]})'


def surname(name):
    if "," in name:                       # PGN style "Fischer, Robert James"
        name = name.split(",")[0]
    words = re.sub(r"[^a-z ]", "", name.lower().replace("-", " ")).split()
    return words[-1] if words else ""


def same(a, b):
    if a.get("moves_sha1") and a["moves_sha1"] == b.get("moves_sha1"):
        return "identical moves"
    key = lambda r: (surname(r["white"]), surname(r["black"]), r["date"].strip()[:4])
    if key(a) == key(b) and key(a)[2].isdigit():
        return "same players and year"
    return None


old, external = {}, []
if CSV.exists():
    with open(CSV, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("source", "vidium") in ("", "vidium"):
                old[r["episode"]] = r
            else:
                external.append({c: r.get(c, "") for c in COLS})

rows = []
for ep in sorted(p for p in (ROOT / "episodes").iterdir() if (p / "game.pgn").exists()):
    no, kind = ep.name.split("-")[:2]
    r = {"no": no, "rubric": RUBRIC.get(kind, kind), "source": "vidium", "episode": ep.name, **info(ep / "game.pgn")}
    for k in KEEP:
        r[k] = old.get(ep.name, {}).get(k, "")
    rows.append(r)
rows += external

if len(sys.argv) > 1:   # check mode: is this candidate already made?
    cand_path = Path(sys.argv[1]).resolve()
    cand = info(cand_path)
    own = cand_path.parent.name   # a candidate already sitting in its episode folder is not its own duplicate
    hits = [(label(r), why) for r in rows if r["episode"] != own and (why := same(cand, r))]
    for ep, why in hits:
        print(f"DUPLICATE of {ep}: {why}")
    print("not made yet" if not hits else "")
    sys.exit(1 if hits else 0)

# a row whose notes say "remake:<no>" is an intentional remake of that game and is not reported
remake = lambda a, b: f'remake:{b["no"]}' in a["notes"] or f'remake:{a["no"]}' in b["notes"]
dups = [(label(a), label(b), why) for i, a in enumerate(rows) for b in rows[i + 1:]
        if (why := same(a, b)) and not remake(a, b)]
with open(CSV, "w", encoding="utf-8-sig", newline="") as f:   # BOM so Excel reads it as UTF-8
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    w.writerows(rows)
print(f"games.csv: {len(rows)} game(s)")
for a, b, why in dups:
    print(f"DUPLICATE: {a} and {b} ({why})")
