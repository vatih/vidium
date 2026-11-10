"""Play Lady Gambit Bot Games candidates: Stockfish limited to Elo 2400 on both sides (UCI_LimitStrength).

Run from projects/lady-gambit:
    uv run --with chess python tools/bot_games.py N OUT_DIR [--elo 2400] [--opening "e4 e5 Nf3"]

Plays N games and keeps only the ones worth an episode: checkmate, 30-70 plies, no promotion, and one clear
turning point (the eval swings >= 300 cp on one move after a roughly level position). Each kept game is
written as OUT_DIR/cand-<k>.pgn with the turning point in a comment, and listed with its eval trace so the
best one can be picked. Duplicates against games.csv are checked afterwards with tools/games_csv.py.
"""
import argparse
from pathlib import Path

import chess
import chess.engine
import chess.pgn

SF = Path(__file__).resolve().parents[3] / "engines" / "stockfish" / "stockfish" / "stockfish-windows-x86-64-universal.exe"

ap = argparse.ArgumentParser()
ap.add_argument("n", type=int)
ap.add_argument("out")
ap.add_argument("--elo", type=int, default=2400)
ap.add_argument("--opening", default="")
ap.add_argument("--movetime", type=float, default=0.15)
a = ap.parse_args()
out = Path(a.out)
out.mkdir(parents=True, exist_ok=True)

bot = chess.engine.SimpleEngine.popen_uci(str(SF))
bot.configure({"UCI_LimitStrength": True, "UCI_Elo": a.elo, "Threads": 1, "Hash": 64})
judge = chess.engine.SimpleEngine.popen_uci(str(SF))
judge.configure({"Threads": 8, "Hash": 512})

kept = 0
for g in range(a.n):
    b = chess.Board()
    for s in a.opening.split():
        b.push_san(s)
    promo = False
    while not b.is_game_over(claim_draw=True) and b.ply() < 140:
        bot.configure({"Clear Hash": None})
        m = bot.play(b, chess.engine.Limit(time=a.movetime)).move
        promo |= m.promotion is not None
        b.push(m)
    if not b.is_checkmate() or promo or not 30 <= b.ply() <= 70:
        print(f"game {g}: skip ({b.result(claim_draw=True)}, {b.ply()} plies{', promotion' if promo else ''})", flush=True)
        continue
    # eval trace (White's view) to find the turning point
    t = chess.Board()
    evs = [judge.analyse(t, chess.engine.Limit(depth=14))["score"].white().score(mate_score=3000)]
    for m in b.move_stack:
        t.push(m)
        if t.is_game_over():
            evs.append(3000 if t.turn == chess.BLACK else -3000)
        else:
            evs.append(judge.analyse(t, chess.engine.Limit(depth=14))["score"].white().score(mate_score=3000))
    swings = [(abs(evs[i + 1] - evs[i]), i + 1) for i in range(len(evs) - 1) if abs(evs[i]) <= 120]
    if not swings or max(swings)[0] < 300:
        print(f"game {g}: skip (no clear turning point)", flush=True)
        continue
    size, ply = max(swings)
    game = chess.pgn.Game.from_board(b)
    game.headers.update({"Event": "Lady Gambit Bot Games", "Site": "?", "Date": "????.??.??",
                         "White": "Ruby (bot)", "Black": "Onyx (bot)"})
    node = game
    for i, _ in enumerate(b.move_stack, 1):
        node = node.variations[0]
        if i == ply:
            node.comment = f"turning point: eval {evs[i - 1]:+} -> {evs[i]:+}"
    kept += 1
    (out / f"cand-{kept}.pgn").write_text(str(game) + "\n", encoding="utf-8")
    print(f"game {g}: KEEP cand-{kept} {b.result()} {b.ply()} plies, turning point ply {ply} "
          f"({evs[ply - 1]:+} -> {evs[ply]:+}) | evals {' '.join(str(e) for e in evs)}", flush=True)
bot.quit()
judge.quit()
