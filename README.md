This uses z3 to check if a thermo sudoku puzzle where one cell can be empty has a single solution

# Rules:

Fill the grid with digits 1 - 6 such that

1. No digit is repeated in a row, column, or box
2. Digits on a thermometer strictly increase from the bulb to the tip
3. A single cell on the grid is empty

# Usage

Run this using `uv run solver.py`
This project depends on the z3-solver package.

# Playing

Play at https://sudokupad.app/3luzys3dpe
or https://tinyurl.com/27dtva58
