# Task 2: Chess Board State Management

## Goal
Implement a `ChessBoard` class that handles the state of the chess game, including move validation, game ending conditions, and board persistence.

## Design
- `ChessBoard` class:
    - `board`: `chess.Board` instance.
    - `make_move(move_uci)`: Execute a move if it's legal.
    - `get_legal_moves()`: Return all legal moves in UCI notation.
    - `get_fen()`: Get the FEN representation.
    - `is_game_over()`: Returns True/False with the result.
- Persistence:
    - Save/Load FEN from a hidden file (e.g., `.chess_state.json`) to maintain state between tool calls.
    - This allows Gemini CLI to interact with the board as a "stateful tool" even across independent tool executions.

## Steps
1. Implement `ChessBoard` in `src/chess_gemini/board.py`.
2. Add methods for UCI move execution and validation.
3. Implement persistence logic (saving/loading FEN).
4. Write tests for basic board operations in `tests/test_board.py`.
