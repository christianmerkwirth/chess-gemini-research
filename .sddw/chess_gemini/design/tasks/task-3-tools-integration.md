# Task 3: Legal Moves and Engine Tools

## Goal
Implement the tools that Gemini CLI will use to interact with the board and the chess engine.

## Design
- `Tools` class (or module):
    - `get_legal_moves()`: Returns a list of legal moves for the current board state in UCI format (e.g., `['e2e4', 'd2d4', ...]`).
    - `play_move(move_uci)`: Executes Gemini's move on the board state.
    - `get_opponent_move(skill_level=10, time_limit=0.1)`: Invokes Stockfish to generate a move for the opponent.
    - `reset_game()`: Starts a new game.
    - `get_board_status()`: Returns FEN, board visualization (ASCII), and game status.
- Engine Integration:
    - Use `chess.engine` to interface with a locally installed Stockfish binary.
    - Allow configuration of engine parameters (skill level, depth).

## Steps
1. Implement tools in `src/chess_gemini/tools.py`.
2. Configure Stockfish integration using `chess.engine.SimpleEngine`.
3. Ensure tools can read/write the state from Task 2.
4. Add tests for engine move generation and move execution.
