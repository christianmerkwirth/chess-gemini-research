# Task 4: Gameplay Prompting

## Goal
Define the system prompt for Gemini CLI to effectively play chess using the implemented tools.

## Design
- A system prompt that:
    - Sets the persona of a competitive chess player.
    - Explicitly lists and explains the available tools.
    - Instructs on the UCI format (e.g., `e2e4`, `g1f3`).
    - Defines the loop:
        1. Call `get_board_status` to see the current FEN and visualization.
        2. Call `get_legal_moves` to see available options.
        3. Decide on a move based on chess principles.
        4. Call `play_move(move_uci)`.
        5. Call `get_opponent_move()` to get Stockfish's response.
        6. Repeat.
    - Mentions game-over detection using `get_board_status`.

## Steps
1. Create `src/chess_gemini/prompts/chess_player.md`.
2. Draft the system prompt with clear tool usage instructions.
3. Test the prompt by manual execution (if possible) or refinement.
