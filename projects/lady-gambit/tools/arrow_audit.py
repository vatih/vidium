"""Audit an episode's arrows against the board at the moment they show.
Usage: uv run --with chess python tools/arrow_audit.py episodes/NN-slug   (after build.py)
Flags: EMPTY-FROM (no piece on the arrow's start), NO-TARGET (threat arrow pointing at an empty square),
MOVES (moves landing while the arrow shows), LONG (> 6 s)."""
import json, sys
from pathlib import Path
import chess, chess.pgn
ep = Path(sys.argv[1])
t = json.loads((ep / "tools/timing.json").read_text(encoding="utf-8"))
lines = json.loads((ep / "tools/lines.json").read_text(encoding="utf-8"))
g = chess.pgn.read_game(open(ep / "game.pgn", encoding="utf-8"))
b = g.board(); boards = [b.copy()]
sans = [m for m in g.mainline_moves()]
for m in sans:
    b.push(m); boards.append(b.copy())
for l in lines:
    for s in l.get("whatif", "").split():
        b.push_san(s); boards.append(b.copy())
times = [p["t"] for p in t["plies"]]
def board_at(tau):
    n = sum(1 for x in times if x <= tau)
    return boards[n]
bad = 0
for a in t["arrows"]:
    bd = board_at(a["t"] + 0.01)
    fr, to = chess.parse_square(a["from"]), chess.parse_square(a["to"])
    flags = []
    if bd.piece_at(fr) is None: flags.append("EMPTY-FROM")
    if a["kind"] == "threat" and bd.piece_at(to) is None: flags.append("NO-TARGET")
    mv = sum(1 for x in times if a["t"] < x - 0.5 < a["u"])
    if mv: flags.append(f"MOVES={mv}")
    if a["u"] - a["t"] > 6: flags.append("LONG")
    pc = bd.piece_at(fr)
    print(f"{a['t']:7.2f}-{a['u']:7.2f} {a['from']}->{a['to']} {a['kind']:6} {pc.symbol() if pc else '.'} {' '.join(flags)}")
    bad += any(f in ("EMPTY-FROM",) for f in flags)
sys.exit(1 if bad else 0)
