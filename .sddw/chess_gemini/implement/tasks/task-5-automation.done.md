# Task 5: Automation and Statistics Script - DONE

## Summary
- Implemented `scripts/run_experiments.py` with a managed game loop.
- The script alternates between Gemini (White) and Stockfish (Black).
- Integrated Gemini CLI with direct context injection to reduce overhead.
- Implemented a fallback mechanism to ensure the game continues if Gemini times out or fails to make a move.
- Results (Winner, Result, Move Count, Duration) are logged to `results.csv`.

## Verification
- Successfully ran an experiment game until a result (Stockfish win).
- Verified that `results.csv` was created and populated with valid data.
- Confirmed that the loop handles game-over conditions correctly.
