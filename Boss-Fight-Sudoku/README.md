# Boss Fight Sudoku

## Connection to Previous Steps
This standalone project applies recursion and backtracking to a classic
constraint problem: filling a 9x9 Sudoku grid. It extends earlier row and
column loop checks to the 3x3 subgrid constraint.

## Features and Concepts Used
- 9x9 grid represented as a list of lists
- Row, column, and 3x3 subgrid validation
- Recursive backtracking in solve()
- Grid cell reset on failed recursion
- Readable grid output with row and column separators

## File Structure
- sudoku_solver.py: contains is_valid, solve, print_grid, and the entry-point call

## How to Run
Run the file directly:

python sudoku_solver.py