def is_valid(grid, r, c, num):
    """Return True if num can be placed at grid[r][c] without conflict.

    Checks the row, column, and 3x3 subgrid containing (r, c) for any
    existing occurrence of num.
    """
    start_r = (r//3) * 3
    start_c = (c//3) * 3
    for i1 in range(9):
        if grid[r][i1] == num:
            return False
        elif grid[i1][c] == num:
            return False                
    for i2 in range(start_r,start_r+3):
        for j2 in range(start_c,start_c+3):
            if grid[i2][j2] == num:
                return False
    return True

def solve(grid):
    """Solve the Sudoku grid in place using backtracking.

    Finds the first empty cell (value 0), tries digits 1 to 9, recurses
    on each valid placement, and resets the cell on failure.
    Returns True when the grid is fully filled, False otherwise.
    """
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                for num in range(1,10):
                    if (is_valid(grid,r,c,num)):
                        grid[r][c] = num
                        if solve(grid):
                            return True
                        grid[r][c] = 0  
                return False              
    return True


def print_grid(grid):
    """Print the 9x9 grid with row and column separators.

    Prints a dashed line before each group of three rows and after
    the last row, and separates column groups of three with ' | '.
    """
    for r in range(len(grid)):
        if r%3==0:
            print('------------------------------')
        for c in range(len(grid[0])):
            if (c+1)%3==0:
                print(grid[r][c], end=' | ')            
            else:    
                print(grid[r][c], end='  ')

        print()
    print('---------------------------')


if __name__ == '__main__':
    grid = [[0 for _ in range(9)] for _ in range(9)]
    solve(grid)
    print_grid(grid)