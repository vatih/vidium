"""Stockfish view of a game's final position: eval + best line (SAN) for the side to move.
Usage: uv run --with chess python tools/resign_line.py episodes/NN-*/game.pgn [depth]"""
import sys, chess, chess.pgn, chess.engine
from pathlib import Path
SF = Path(__file__).resolve().parents[3] / "engines/stockfish/stockfish.exe"
if not SF.exists(): SF = next((Path(__file__).resolve().parents[3] / "engines/stockfish").rglob("stockfish*.exe"))
g = chess.pgn.read_game(open(sys.argv[1])); b = g.end().board()
depth = int(sys.argv[2]) if len(sys.argv) > 2 else 24
with chess.engine.SimpleEngine.popen_uci(str(SF)) as eng:
    infos = eng.analyse(b, chess.engine.Limit(depth=depth), multipv=3)
    for info in infos:
        print(info["score"].white(), b.variation_san(info["pv"][:12]))
