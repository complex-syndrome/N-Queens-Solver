import random

from utils.consts import DEFAULT_MAX_STEPS
from utils.result import Result
from utils.tools import print_


def solve_min_conflicts(result: Result, max_steps=DEFAULT_MAX_STEPS, print_out=True, tracemalloc=False) -> None:
    """
    An algorithm used to solve boards with large n, uses max_steps and chooses random path to solve the board.
    Ensure adequate max_steps to solve for large n.

    Args:
        result (Result): The board to solve
        max_steps (int, optional): The max steps to take. Defaults to DEFAULT_MAX_STEPS.
        print_out (bool, optional): Prints out debugging information. Defaults to True.
        tracemalloc (bool, optional): Records memory use, affects performance. Defaults to False.
    """
    result.start_timer()
    
    if tracemalloc:
        result.start_mem()
    
    # Index as columns, Elements as rows
    n = result.n
    solution = list(range(n))
    random.shuffle(solution)
    
    def count_conflicts(col: int, row: int) -> int:
        res = 0
        for c in range(n):
            if c == col:    
                continue
            elif solution[c] == row or abs(c - col) == abs(solution[c] - row):  
                res += 1    # |x1 - x2| == |y1 - y2| == Same diagonal
        return res    
    
    for step in range(max_steps):
        result.step()
        
        # Count current conflicts for each queen
        conflicts = [count_conflicts(c, solution[c]) for c in range(n)]
        
        # Debug infinite loops early on
        if step > 3000 and print_out:
            print(f"Hitting soft limit of 3000 (at {step}), tracking conflicts: {conflicts}")
        
        # Return success if no conflicts
        if sum(conflicts) == 0:
            if tracemalloc:
                result.record_mem_usage()
            result.record_elapsed_time()
            result.map_idx_column(solution)
            return

        # random restart every few iterations to prevent dead ends
        if step % (n * 5) == 0 and step > 0:
            random.shuffle(solution)
            
        # Select a row to fix and get the queen's column
        fix = random.choice([c for c in range(n) if conflicts[c] > 0])
        
        # By placing the queen on different row which has lesser (least) conflicts 
        # if 2 cols have the same least conflict then randomly choose one
        row_conflicts = [count_conflicts(fix, row) for row in range(n)]
        min_conflict = min(row_conflicts)
        best_rows = [r for r in range(n) if row_conflicts[r] == min_conflict]
        solution[fix] = random.choice(best_rows)

    print_(
        f"[FAILED] Unable to get solution under {max_steps=} steps. Maybe make it a larger number?",
        success=False, print_out=print_out
    )
    result.reset()