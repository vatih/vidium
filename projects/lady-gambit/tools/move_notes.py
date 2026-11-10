"""Idea notes per move, so the script can explain plans instead of listing squares.

Usage: uv run --with chess python tools/move_notes.py episodes/NN-slug [depth]
Writes episodes/NN-slug/tools/notes.txt and prints it.

Per ply: SAN, Stockfish eval after the move (White's view), the engine's best move when the game move differs
(with the eval swing), and plain facts a commentator can turn into a plan:
  threat    what the mover would play next if the opponent passed (null-move search), e.g. "threat Bxh7+"
  hits      enemy pieces the moved piece now attacks that are undefended or worth more than it
  pins      pins created against the enemy king/queen
  opens     files/diagonals the move opened for the mover's own rooks/bishops/queen
  frees     own pieces whose moves were blocked by the pawn/piece that moved
  castle / check / capture / promotion / pawn break (pawn move that attacks an enemy pawn)
Use these as raw material: say WHY (aim, threat, plan, prevention) and group quiet moves under one idea.
"""
import logging
import sys
from pathlib import Path

import chess
import chess.engine
import chess.pgn

logging.getLogger("chess.engine").setLevel(logging.ERROR)
ep = Path(sys.argv[1]).resolve()
depth = int(sys.argv[2]) if len(sys.argv) > 2 else 16
root = Path(__file__).resolve().parents[3]
SF = root / "engines/stockfish/stockfish.exe"
if not SF.exists():
    SF = next((root / "engines/stockfish").rglob("stockfish*.exe"))

VAL = {chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3, chess.ROOK: 5, chess.QUEEN: 9, chess.KING: 100}
NAME = {chess.PAWN: "pawn", chess.KNIGHT: "knight", chess.BISHOP: "bishop", chess.ROOK: "rook",
        chess.QUEEN: "queen", chess.KING: "king"}
sq = chess.square_name


def ev(info):
    s = info["score"].white()
    return f"#{s.mate()}" if s.is_mate() else f"{s.score() / 100:+.1f}"


def cp(info):
    s = info["score"].white()
    return (10000 if s.mate() > 0 else -10000) if s.is_mate() else s.score()


def facts(before, move, after):
    out, me, them = [], before.turn, not before.turn
    p = before.piece_at(move.from_square)
    if before.is_castling(move):
        out.append("castles " + ("short" if chess.square_file(move.to_square) == 6 else "long"))
    if before.is_capture(move):
        cap = before.piece_at(move.to_square) or chess.Piece(chess.PAWN, them)
        out.append(f"takes {NAME[cap.piece_type]}")
    if move.promotion:
        out.append("promotes")
    if after.is_check():
        out.append("check")
    # pieces the moved piece now attacks
    hits = []
    for t in after.attacks(move.to_square):
        q = after.piece_at(t)
        if q and q.color == them and q.piece_type != chess.KING:
            loose = not after.attackers(them, t)
            if loose or VAL[q.piece_type] > VAL[p.piece_type]:
                hits.append(f"{NAME[q.piece_type]} {sq(t)}" + (" (loose)" if loose else ""))
    if hits:
        out.append("hits " + ", ".join(hits))
    # pins against the enemy king / queen
    for t in chess.SquareSet(after.occupied_co[them]):
        if after.is_pinned(them, t) and not before.is_pinned(them, t):
            out.append(f"pins {NAME[after.piece_at(t).piece_type]} {sq(t)} to king")
    if p.piece_type == chess.PAWN and chess.square_file(move.from_square) == chess.square_file(move.to_square):
        if any(after.piece_at(t) == chess.Piece(chess.PAWN, them) for t in after.attacks(move.to_square)):
            out.append("pawn break")
    # lines the move opened for own long-range pieces
    opened = set()
    for t in chess.SquareSet(before.occupied_co[me]) - {move.from_square}:
        q = before.piece_at(t)
        if q.piece_type in (chess.BISHOP, chess.ROOK, chess.QUEEN):
            gained = after.attacks(t) - before.attacks(t)
            if len(gained) >= 2:
                opened.add(f"{NAME[q.piece_type]} {sq(t)}")
    if opened:
        out.append("opens line for " + ", ".join(sorted(opened)))
    return out


def threat(after, eng, depth):
    """Best move for the side that just moved if the opponent passed."""
    if after.is_check():
        return None
    b = after.copy(stack=False)
    b.push(chess.Move.null())
    if b.is_check():
        return None
    info = eng.analyse(b, chess.engine.Limit(depth=max(10, depth - 4)))
    mv = info["pv"][0]
    base = eng.analyse(after, chess.engine.Limit(depth=max(10, depth - 4)))
    gain = cp(info) - cp(base)
    gain = gain if b.turn == chess.WHITE else -gain
    if gain < 120:          # not a real threat
        return None
    return b.san(mv) + (f" (mate)" if info["score"].white().is_mate() else "")


game = chess.pgn.read_game(open(ep / "game.pgn", encoding="utf-8"))
board = game.board()
rows = [f"{game.headers.get('White')} vs {game.headers.get('Black')} · {game.headers.get('Opening', '')}",
        "ply  move       eval   engine-best (swing)      facts"]
with chess.engine.SimpleEngine.popen_uci(str(SF)) as eng:
    prev = eng.analyse(board, chess.engine.Limit(depth=depth))
    for ply, move in enumerate(game.mainline_moves(), 1):
        before = board.copy(stack=False)
        san = board.san(move)
        best = prev["pv"][0] if prev.get("pv") else None
        board.push(move)
        info = eng.analyse(board, chess.engine.Limit(depth=depth))
        alt = ""
        if best and best != move:
            swing = (cp(info) - cp(prev)) * (1 if before.turn == chess.WHITE else -1)
            if swing <= -60:
                alt = f"{before.san(best)} ({swing / 100:+.1f})"
        f = facts(before, move, board)
        t = threat(board, eng, depth)
        if t:
            f.append(f"threat {t}")
        num = f"{(ply + 1) // 2}{'.' if ply % 2 else '...'}"
        rows.append(f"{ply:>3}  {num + san:<10} {ev(info):>6}  {alt:<22}  {'; '.join(f)}")
        prev = info

text = "\n".join(rows)
(ep / "tools/notes.txt").write_text(text + "\n", encoding="utf-8")
print(text)
