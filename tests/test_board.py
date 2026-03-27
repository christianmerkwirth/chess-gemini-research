import os
import pytest
from chess_gemini.board import ChessBoard

@pytest.fixture
def board():
    state_file = ".test_chess_state.json"
    if os.path.exists(state_file):
        os.remove(state_file)
    cb = ChessBoard(state_file=state_file)
    yield cb
    if os.path.exists(state_file):
        os.remove(state_file)

def test_initial_board(board):
    assert board.get_fen() == "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
    assert "r n b q k b n r" in board.get_visual()

def test_make_move(board):
    success, msg = board.make_move("e2e4")
    assert success
    assert board.get_fen().startswith("rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq")

def test_illegal_move(board):
    success, msg = board.make_move("e2e5")
    assert not success
    assert "Illegal move" in msg

def test_persistence(board):
    board.make_move("e2e4")
    fen = board.get_fen()
    
    # Create a new board object with the same state file
    new_board = ChessBoard(state_file=board.state_file)
    assert new_board.get_fen() == fen

def test_reset(board):
    board.make_move("e2e4")
    board.reset()
    assert board.get_fen() == "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
