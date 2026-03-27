import os
import shutil
import chess.engine
from chess_gemini.board import ChessBoard

# Constants for engine configuration
STOCKFISH_PATH = shutil.which("stockfish") or "/usr/games/stockfish"

def get_board():
    """Returns a ChessBoard instance with the current state."""
    return ChessBoard()

def get_legal_moves():
    """
    Returns a list of all legal moves for the current board state in UCI format (e.g., ['e2e4', 'g1f3']).
    Use this to see what moves are available for your current turn.
    """
    board = get_board()
    return board.get_legal_moves()

def play_move(move_uci: str):
    """
    Executes a chess move in UCI format (e.g., 'e2e4', 'g1f3').
    Updates the stateful board and returns success status.
    
    Args:
        move_uci: The move to play in Universal Chess Interface (UCI) format.
    """
    board = get_board()
    success, message = board.make_move(move_uci)
    return {"success": success, "message": message, "fen": board.get_fen()}

def get_opponent_move(skill_level: int = 5, time_limit: float = 0.1):
    """
    Asks the Stockfish engine to generate and execute a move for the opponent (Black).
    Returns the move made and the new board state.
    
    Args:
        skill_level: Engine strength from 0 to 20.
        time_limit: Time in seconds allowed for the engine to think.
    """
    board_obj = get_board()
    if board_obj.board.is_game_over():
        return {"error": "Game is already over.", "result": board_obj.board.result()}

    try:
        with chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH) as engine:
            engine.configure({"Skill Level": skill_level})
            result = engine.play(board_obj.board, chess.engine.Limit(time=time_limit))
            move = result.move
            if move:
                move_uci = move.uci()
                board_obj.make_move(move_uci)
                return {
                    "move": move_uci,
                    "fen": board_obj.get_fen(),
                    "game_over": board_obj.board.is_game_over(),
                    "result": board_obj.board.result() if board_obj.board.is_game_over() else None
                }
            return {"error": "Engine failed to produce a move."}
    except Exception as e:
        return {"error": f"Failed to connect to Stockfish: {str(e)}"}

def reset_game():
    """Resets the chess board to the standard starting position and clears history."""
    board = get_board()
    board.reset()
    return {"message": "Game reset.", "fen": board.get_fen()}

def get_board_status():
    """
    Returns the current state of the board, including FEN, ASCII visual, and result.
    Use this at the start of your turn to understand the position.
    """
    board = get_board()
    is_over, result = board.is_game_over()
    return {
        "fen": board.get_fen(),
        "visual": board.get_visual(),
        "is_game_over": is_over,
        "result": result,
        "side_to_move": "white" if board.board.turn == chess.WHITE else "black"
    }
