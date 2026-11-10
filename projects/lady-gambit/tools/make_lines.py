"""Turn an episode's tools/script.py (compact spec) into tools/lines.json and check it.

Usage: uv run --with chess python tools/make_lines.py episodes/NN-slug

script.py defines LINES = [dict(t="text", c=[(ply, "cueword"), ...], fx=[...], whatif="SAN ...", rewind=True), ...]
- plies = [first cue ply, last cue ply], or [0, 0] without cues
- whatif plies continue after the last real ply
na=True on a line = no arrow needed although it uses an attack word (e.g. "safe from any pin").
Checks: cue words appear in order, every real ply is covered exactly once in order, what-if SAN is legal,
and repeated words inside a line / in neighbouring lines (Lady Gambit style: no nearby repetition).
"""
import json
import re
import runpy
import sys
from pathlib import Path

import chess
import chess.pgn

ep = Path(sys.argv[1]).resolve()
spec = runpy.run_path(str(ep / "tools/script.py"))["LINES"]
game = chess.pgn.read_game(open(ep / "game.pgn", encoding="utf-8"))
board = game.board()
for m in game.mainline_moves():
    board.push(m)
n_real = board.ply()

norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
STOP = set("""the and with from that this then into over were was had have would could after their there where what
when which while again also back only just went came took move moves moved king white black queen rook bishop knight pawn
game check""".split())

lines, problems, covered = [], [], []
for i, s in enumerate(spec, 1):
    words = s["t"].split()
    keys = [norm(w) for w in words]
    after = 0
    for ply, cue in s.get("c", []):
        k = next((j for j in range(after, len(words)) if keys[j] == norm(cue)), None)
        if k is None:
            problems.append(f"line {i}: cue {cue!r} not found (in order) in {s['t']!r}")
        else:
            after = k
    cues = s.get("c", [])
    plies = [cues[0][0], cues[-1][0]] if cues else [0, 0]
    if plies[0] and plies[0] <= n_real:
        covered.extend(range(plies[0], plies[1] + 1))
    rep = {w for w in keys if len(w) >= 4 and w not in STOP and keys.count(w) > 1 and not re.fullmatch(r"[a-h][1-8]", w)}
    if rep:
        problems.append(f"line {i}: repeated inside line: {sorted(rep)}")
    line = {"text": s["t"], "plies": plies}
    if cues:
        line["cues"] = [[p, w] for p, w in cues]
    for k in ("fx", "whatif", "rewind", "lead"):
        if k in s:
            line[k] = s[k]
    lines.append(line)

for i in range(1, len(lines)):
    a = {norm(w) for w in lines[i - 1]["text"].split()}
    b = {norm(w) for w in lines[i]["text"].split()}
    rep = {w for w in a & b if len(w) >= 5 and w not in STOP and not re.fullmatch(r"[a-h][1-8]", w)}
    if rep:
        print(f"note: lines {i}/{i + 1} share {sorted(rep)}")

# Idea check (user, 2026-11-05): lines must explain plans, not just list "X to d5, Y to e4".
# A line covering real moves needs at least one word that gives a reason/aim/threat/plan.
IDEA = re.compile(r"\b(aim\w*|threat\w*|attack\w*|hit\w*|pin\w*|prepar\w*|plan\w*|idea|so|because|since|"
                  r"target\w*|pressure|control\w*|open\w*|break|defen\w*|guard\w*|stop\w*|prevent\w*|free\w*|"
                  r"trap\w*|eye\w*|support\w*|room|chas\w*|win\w*|trad\w*|sacrific\w*|offer\w*|gave|giv\w*|"
                  r"challeng\w*|fight\w*|claim\w*|grab\w*|centre|center|safe\w*|weak\w*|expos\w*|race|"
                  r"heading|toward\w*|ready|why|meant|wanted|hoping|instead|tempo|squeez\w*|blockad\w*|"
                  r"escape\w*|mate|mating|threaten\w*|lever|outpost|kingside|queenside|initiative)\b", re.I)
flat = []
for i, (s, line) in enumerate(zip(spec, lines), 1):
    if line["plies"][0] and line["plies"][0] <= n_real and not s.get("whatif") and not IDEA.search(s["t"]):
        flat.append(i)
move_lines = sum(1 for l in lines if l["plies"][0] and l["plies"][0] <= n_real)
if flat:
    print(f"note: {len(flat)}/{move_lines} move lines only narrate (no aim/threat/plan word): {flat}")
if move_lines and len(flat) / move_lines > 0.25:
    problems.append(f"too many narration-only lines ({len(flat)}/{move_lines}); explain the idea behind the moves "
                    f"(see tools/notes.txt from move_notes.py)")

# Arrow check (user, 2026-11-05): when a line speaks of an attack/threat/pin/aim, the board must show it with an
# arrow (fx arrow). Knight arrows are drawn as an L by build.py automatically. Suggestions come from the position.
ATTACK = re.compile(r"\b(attack\w*|hit|hits|hitting|threat\w*|pin|pins|pinn\w*|chas\w*|kick\w*|aim\w*|target\w*|"
                    r"eye|eyes|eyed|eyeing|skewer\w*|fork\w*|pressure\w*|x-ray\w*)\b", re.I)
pos = [game.board()]
for m in game.mainline_moves():
    b = pos[-1].copy(stack=False); b.push(m); pos.append(b)
moves = list(game.mainline_moves())
VAL = {1: 1, 2: 3, 3: 3, 4: 5, 5: 9, 6: 100}


def suggest(ply):
    """Arrows a commentator would draw for real ply `ply`: what the moved piece now attacks, pins, checks."""
    mv, after = moves[ply - 1], pos[ply]
    me, piece = not after.turn, after.piece_at(mv.to_square)
    out = []
    for t in after.attacks(mv.to_square):
        q = after.piece_at(t)
        if q and q.color != me and (q.piece_type == 6 or VAL[q.piece_type] >= VAL[piece.piece_type]
                                    or not after.attackers(not me, t)):
            out.append([chess.square_name(mv.to_square), chess.square_name(t)])
    for t in chess.SquareSet(after.occupied_co[not me]):
        if after.is_pinned(not me, t) and not pos[ply - 1].is_pinned(not me, t):
            pinner = [s for s in after.attackers(me, t)]
            if pinner:
                out.append([chess.square_name(pinner[0]), chess.square_name(t)])
    return out


for i, (s, line) in enumerate(zip(spec, lines), 1):
    if i == 1 or s.get("na") or not ATTACK.search(s["t"]) or any("arrow" in f for f in s.get("fx", [])):
        continue
    p0, p1 = line["plies"]
    sug = [a for p in range(p0, min(p1, n_real) + 1) for a in suggest(p)] if p0 and p0 <= n_real else []
    word = ATTACK.search(s["t"]).group(0)
    problems.append(f"line {i}: says {word!r} but has no arrow; add fx=[dict(at={word!r}, arrow=[from, to], "
                    f"kind='threat')]" + (f" — candidates: {sug}" if sug else ""))

if covered != list(range(1, n_real + 1)):
    missing = sorted(set(range(1, n_real + 1)) - set(covered))
    problems.append(f"real plies not covered once in order; missing {missing[:10]}, dupes {len(covered) - len(set(covered))}")

wi = [s for s in spec if "whatif" in s]
b2 = board.copy()
nxt = n_real + 1
for s in wi:
    sans = s["whatif"].split()
    for san in sans:
        try:
            b2.push_san(san)
        except ValueError as e:
            problems.append(f"whatif {san!r}: {e}")
    cue_plies = [p for p, _ in s.get("c", [])]
    if cue_plies and (cue_plies[0] != nxt or cue_plies[-1] != nxt + len(sans) - 1):
        problems.append(f"whatif cues should run {nxt}..{nxt + len(sans) - 1}, got {cue_plies}")
    nxt += len(sans)

if problems:
    print("\n".join(problems))
    sys.exit(1)
(ep / "tools/lines.json").write_text(json.dumps(lines, ensure_ascii=False, indent=1), encoding="utf-8")
chars = sum(len(l["text"]) for l in lines)
print(f"ok: {len(lines)} lines, {n_real} plies, {chars} characters -> tools/lines.json")
