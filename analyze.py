import chess
import chess.engine
import shutil

STOCKFISH_PATH = shutil.which("stockfish") or "/usr/games/stockfish"
fen = "1rb5/2qp1k2/4p2p/3B3P/pp1bPPn1/8/PPP3P1/1K1R3R w - - 0 24"
board = chess.Board(fen)
with chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH) as engine:
    result = engine.analyse(board, chess.engine.Limit(time=2.0))
    print(result["pv"][:3])
