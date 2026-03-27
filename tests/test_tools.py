import os
import pytest
from chess_gemini.tools import (
    get_legal_moves, play_move, get_opponent_move, 
    reset_game, get_board_status
)

@pytest.fixture(autouse=True)
def clean_state():
    state_file = ".chess_state.json"
    if os.path.exists(state_file):
        os.remove(state_file)
    yield
    if os.path.exists(state_file):
        os.remove(state_file)

def test_reset_and_status():
    reset_game()
    status = get_board_status()
    assert status["fen"] == "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
    assert not status["is_game_over"]
    assert status["side_to_move"] == "white"

def test_get_legal_moves():
    reset_game()
    moves = get_legal_moves()
    assert "e2e4" in moves
    assert len(moves) == 20

def test_play_move():
    reset_game()
    result = play_move("e2e4")
    assert result["success"]
    assert "e2e4" not in get_legal_moves()

def test_opponent_move():
    reset_game()
    play_move("e2e4")
    result = get_opponent_move(skill_level=1, time_limit=0.1)
    assert "move" in result
    assert result["fen"] != "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1"

def test_game_over_engine():
    # Simple checkmate sequence: 
    # 1. f2f3 e7e5
    # 2. g2g4 d8h4#
    reset_game()
    play_move("f2f3")
    play_move("e7e5")
    play_move("g2g4")
    
    # Let the engine find the mate (h7h5 is more likely, but if it plays d8h4 it's mate)
    # Actually, let's just force the mate and check status.
    play_move("d8h4")
    status = get_board_status()
    assert status["is_game_over"]
    assert status["result"] == "0-1"
