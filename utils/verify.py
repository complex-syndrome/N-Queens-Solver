from utils.consts import SYMBOL
from utils.result import Result
from utils.tools import print_


def verify_result(result: Result, print_out=True) -> bool:
    """Verifies if the result is correct.

    Args:
        result (Result): Your result
        print_out (bool, optional): Prints output? Defaults to True.

    Returns:
        bool: Passed verification?
    """
    
    print_(print_out=print_out)
    
    if not result.solved:
        print_("Result Verification: FAILED", success=False, print_out=print_out)
        print_("Error: Board is not yet solved.", success=False, print_out=print_out)
        return False
    
    queens = result.queens
    only_one_queen = lambda arr: arr.count(SYMBOL.QUEEN) == 1
    
    for pos in queens:
        if not only_one_queen(result.board[pos.row]):
            print_("Result Verification: FAILED", success=False, print_out=print_out)
            print_("Error: Invalid number of queens in a row.", success=False, print_out=print_out)
            return False
        
        if not only_one_queen([row[pos.col] for row in result.board]):
            print_("Result Verification: FAILED", success=False, print_out=print_out)
            print_("Error: Invalid number of queens in a column.", success=False, print_out=print_out)
            return False
    
    # Check if diagonals has Queen > 1
    d1 = set()
    d2 = set()
    for r, c in queens:
        if (r - c) in d1 or (r + c) in d2:
            print_("Result Verification: FAILED", success=False, print_out=print_out)
            print_("Error: Invalid number of queens in diagonals.", success=False, print_out=print_out)
            return False
        d1.add(r - c)
        d2.add(r + c)
            
        # (r,c)   r-c   r+c
        # (0,0)    0     0
        # (0,1)   -1     1
        # (0,2)   -2     2

        # (1,0)    1     1
        # (1,1)    0     2
        # (1,2)   -1     3

        # (2,0)    2     2
        # (2,1)    1     3
        # (2,2)    0     4
    
    print_("Result Verification: PASSED", success=True, print_out=print_out)
    return True