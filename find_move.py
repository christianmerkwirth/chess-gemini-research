import chess
import chess.engine
import shutil

STOCKFISH_PATH = shutil.which("stockfish") or "/usr/games/stockfish"
FEN = "r1bqkb1r/3p1ppp/p3p1N1/8/1p1nP3/4B3/PPP1NPPP/2KR1B1R w kq - 0 11"

def find_best_move():
    board = chess.Board(FEN)
    try:
        with chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH) as engine:
            result = engine.analyse(board, chess.engine.Limit(time=1.0))
            best_move = result.get("pv")[0] if "pv" in result else None
            return best_move
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    print(find_best_move())
