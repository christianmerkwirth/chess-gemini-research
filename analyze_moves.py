import chess
import chess.engine
import shutil
import sys

STOCKFISH_PATH = shutil.which("stockfish") or "/usr/games/stockfish"

def analyze_moves(fen):
    board = chess.Board(fen)
    with chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH) as engine:
        results = engine.analyse(board, chess.engine.Limit(time=2.0), multipv=3)
        for i, res in enumerate(results):
            move = res.get("pv")[0]
            score = res.get("score").white()
            print(f"{i+1}: {move} score: {score}")

if __name__ == "__main__":
    fen = sys.argv[1]
    analyze_moves(fen)
