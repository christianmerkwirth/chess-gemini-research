import json
import os
import chess

STATE_FILE = ".chess_state.json"

class ChessBoard:
    def __init__(self, state_file=STATE_FILE):
        self.state_file = state_file
        self.board = chess.Board()
        self.move_history = []
        self.load()

    def reset(self):
        """Resets the board to the starting position."""
        self.board = chess.Board()
        self.move_history = []
        self.save()

    def make_move(self, move_uci):
        """Executes a move in UCI format if it's legal."""
        try:
            move = chess.Move.from_uci(move_uci)
            if move in self.board.legal_moves:
                self.board.push(move)
                self.move_history.append(move_uci)
                self.save()
                return True, "Move executed."
            else:
                return False, f"Illegal move: {move_uci}"
        except Exception as e:
            return False, f"Invalid move format: {str(e)}"

    def get_legal_moves(self):
        """Returns a list of legal moves in UCI format."""
        return [move.uci() for move in self.board.legal_moves]

    def get_fen(self):
        """Returns the FEN representation of the board."""
        return self.board.fen()

    def get_visual(self):
        """Returns an ASCII representation of the board."""
        return str(self.board)

    def is_game_over(self):
        """Checks if the game is over and returns the result."""
        if self.board.is_game_over():
            return True, self.board.result()
        return False, None

    def save(self):
        """Saves the current board state (FEN) and history to a file."""
        with open(self.state_file, "w") as f:
            json.dump({
                "fen": self.board.fen(),
                "history": self.move_history
            }, f)

    def load(self):
        """Loads the board state from a file if it exists."""
        if os.path.exists(self.state_file):
            try:
                with open(self.state_file, "r") as f:
                    data = json.load(f)
                    self.board = chess.Board(data["fen"])
                    self.move_history = data.get("history", [])
            except Exception:
                self.board = chess.Board()
                self.move_history = []
        else:
            self.board = chess.Board()
            self.move_history = []
