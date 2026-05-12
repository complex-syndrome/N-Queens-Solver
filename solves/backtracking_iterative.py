from utils.position import Position
from utils.result import Result


def solve_backtracking_iterative(result: Result, tracemalloc=False) -> None:
    """Backtracking algorithm, but uses stack to make it iterative instead of recursive.

    Args:
        result (Result): The N-Queens board to solve
        tracemalloc (bool, optional): Records memory use, affects performance. Defaults to False.
    """
    solutions: list[Position] = []
    pos = Position(0, 0)
    
    result.start_timer()
    
    if tracemalloc:
        result.start_mem()
    
    while True:
        while pos.col < result.n:
            result.step()
            
            # Check if safe to put here
            if all(pos.col != col and abs(pos.row - row) != abs(pos.col - col) for row, col in solutions):
                solutions.append(pos.copy())
                pos.row += 1
                pos.col = 0
                break
            else:
                # Check next column in row
                pos.col += 1

        # Backtracks one row before and explores next valid column if exists
        else: 
            if not solutions:
                break   # All possibilities explored, finish the algorithm
            
            else:  # Try next column
                pos = solutions.pop()
                pos.col += 1
        
        # Placed all queens, success
        if pos.row == result.n:
            if tracemalloc:
                result.record_mem_usage()
            result.record_elapsed_time()
            result.map_pos_list(solutions)
            break