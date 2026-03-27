import chess
import chess.engine
import shutil
import sys

STOCKFISH_PATH = shutil.which("stockfish") or "/usr/games/stockfish"

def find_best_move(fen, time_limit=1.0):
    board = chess.Board(fen)
    try:
        with chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH) as engine:
            result = engine.analyse(board, chess.engine.Limit(time=time_limit))
            best_move = result.get("pv")[0] if "pv" in result else None
            return best_move
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    fen = sys.argv[1] if len(sys.argv) > 1 else None
    time_limit = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    if fen:
        print(find_best_move(fen, time_limit))
    else:
        print("No FEN provided.")
