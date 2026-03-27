# Task 6: Verification and Testing

## Goal
Verify the entire system, ensuring that the chess board logic, tools, and automation script work as expected.

## Design
- Unit Tests:
    - Test board state management (moves, FEN, checkmate).
    - Test tools (move execution, engine call).
- Integration Test:
    - A script that runs a full game (maybe with depth 1 for speed).
    - Check that the results are correctly logged.
- Verification:
    - Verify that statistics are correctly calculated across multiple games.

## Steps
1. Implement `tests/test_board.py` for board logic.
2. Implement `tests/test_tools.py` for tool integration.
3. Run `pytest` to ensure all tests pass.
4. Run a test experiment with 2-3 games and check the `results.csv`.
