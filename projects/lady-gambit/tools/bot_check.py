"""Check a hand-written Bot Games line with Stockfish, ply by ply.

Run from projects/lady-gambit:
    uv run --with chess python tools/bot_check.py "e4 e5 Nf3 ..." [DEPTH]

For every ply: the eval after it (White's view), the engine's best move there, and the centipawn loss of
the move played. Flags: ?! loss >= 50, ? >= 120, ?? >= 300. A 2400 bot game should have no ?? except the
one deliberate trap the episode is about. At the end it prints the engine's top 3 for the final position.
"""
import sys
from pathlib import Path

import chess
import chess.engine

SF = Path(__file__).resolve().parents[3] / "engines" / "stockfish" / "stockfish" / "stockfish-windows-x86-64-universal.exe"
moves = sys.argv[1].split()
depth = int(sys.argv[2]) if len(sys.argv) > 2 else 18

eng = chess.engine.SimpleEngine.popen_uci(str(SF))
eng.configure({"Threads": 10, "Hash": 512})
lim = chess.engine.Limit(depth=depth)
b = chess.Board()


def cp(info, pov):
    return info["score"].pov(pov).score(mate_score=10000)


for i, san in enumerate(moves, 1):
    side = b.turn
    before = eng.analyse(b, lim)
    best_san = b.san(before["pv"][0])
    m = b.parse_san(san)
    b.push(m)
    if b.is_game_over():
        print(f"{(i + 1) // 2}{'.' if i % 2 else '...'} {san:8} {b.result()} {'mate' if b.is_checkmate() else ''}")
        break
    after = eng.analyse(b, lim)
    loss = cp(before, side) - (-cp(after, not side))
    flag = "??" if loss >= 300 else "?" if loss >= 120 else "?!" if loss >= 50 else ""
    print(f"{(i + 1) // 2}{'.' if i % 2 else '...'} {san:8}{flag:3} eval {str(after['score'].white()):>8}  best {best_san:7} loss {loss}")
if not b.is_game_over():
    for inf in eng.analyse(b, lim, multipv=3):
        print("  top:", inf["score"].white(), b.variation_san(inf["pv"][:8]))
eng.quit()
