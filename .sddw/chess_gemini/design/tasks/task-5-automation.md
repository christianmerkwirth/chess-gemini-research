# Task 5: Automation and Statistics Script

## Goal
Implement a script to automate multiple games and collect performance statistics.

## Design
- `run_experiments.py` script:
    - Parameters: `num_games`, `engine_skill_level`.
    - Game loop:
        1. Call `reset_game` tool.
        2. Invoke Gemini CLI: `gemini-cli --prompt prompts/chess_player.md --tools src/chess_gemini/tools.py`.
        3. Poll or wait for Gemini to finish a game (this might require Gemini CLI to signal game end).
        4. Alternatively, manage the loop *within* the script by calling Gemini for each move (more control, but different from "Gemini CLI as player").
        5. Let's stick with Gemini CLI being the "player" that calls tools. The script just triggers the episodes.
    - Statistics:
        - Track wins, losses, draws.
        - Number of moves per game.
        - Total time taken.
    - Output: CSV or simple text report.

## Steps
1. Implement `scripts/run_experiments.py`.
2. Define the integration with Gemini CLI.
3. Add logging for game outcomes.
4. Implement the statistics calculation logic.
