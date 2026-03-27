# Task 1: Project Setup

## Goal
Initialize the Python project, set up the directory structure, and configure dependencies.

## Design
- Create `pyproject.toml` with the following dependencies:
    - `python-chess`: Core chess logic and Stockfish interface.
    - `pytest`: For testing.
    - `python-dotenv`: For configuration (if needed).
- Define the project structure:
    - `src/chess_gemini/`: Main package.
    - `tests/`: Test suite.
    - `scripts/`: Automation scripts.
- Ensure Stockfish is available on the system or provide a way to configure its path.

## Steps
1. Create `pyproject.toml` and install dependencies.
2. Initialize the project directory structure.
3. Add a basic `README.md` with instructions on how to install Stockfish.
