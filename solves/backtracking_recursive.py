from utils.consts import SYMBOL
from utils.position import Position
from utils.result import Result


def solve_backtracking_recursive(result: Result, tracemalloc=False, row=0) -> None:
    """The most basic backtracking approach to solve the question. Takes a long time but reliable.

    Args:
        result (Result): The board to solve
        tracemalloc (bool, optional): Records memory use, affects performance. Defaults to False.
        row (int, optional): For recursive purposes. DON'T TOUCH THIS.
    """
    
    if not result.timer_started:
        result.start_timer()
        if tracemalloc:
            result.start_mem()
        
    if row >= result.n:  # Completed all rows without errors
        if tracemalloc:
            result.record_mem_usage()
        result.record_elapsed_time()
        return
    
    for col in range(result.n):
        pos = Position(row, col)
        result.step()
        
        # If safe to place queen 
        if all(pos.col != q.col and abs(pos.row - q.row) != abs(pos.col - q.col) for q in result.queens):
            result.board[pos.row][pos.col] = SYMBOL.QUEEN               # Set Queen First
            
            solve_backtracking_recursive(result, tracemalloc, row+1)    # Try recurse for next row
            if result.solved:
                return                                                  # If all rows no problem, then solution is found
            
            result.board[pos.row][pos.col] = SYMBOL.BLANK               # Remove current test and backTrack if failed (cleanup)

    # No solution (No Queens can exist in this row)
