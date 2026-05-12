from utils.consts import DEFAULT_BOARD_SIZE, SYMBOL
from utils.position import Position
from utils.result import Result
from utils.tools import print_
from utils.verify import verify_result


def tui_game(n=DEFAULT_BOARD_SIZE):
    """
    A very simple TUI game on N-Queens, serves as a prototype for the gui game.
    - Input: 1 2      -> Place Queen at (1,2) [0-Indexed]
    - Input: r        -> Restart
    - Input: q        -> Quit
    """
    # . Q . .
    # . . . Q
    # Q . . .
    # . . Q .
    
    play_space = Result(n)
    hist: list[Position] = []
    while True:
        # User prompt
        play_space.print_board()
        inp = input("\nYour input (row col), u to undo, r to restart, q to quit): ").strip()
        print()
        
        # Check input type
        match inp:
            case 'u':
                if hist:
                    h = hist.pop()
                    play_space.board[h.row][h.col] = SYMBOL.BLANK
                    print_(f"Undone your placement at {h}.", success=True)
                else:
                    print_("There are no steps to undo.", success=False)
                continue
                
            case 'r':
                play_space.reset_board()
                hist = []
                print_("Board resetted.", success=True)
                continue
                    
            case 'q':
                print_("TQ for playing!", success=True)
                return
        
        # Pos variable
        try:
            x, y = map(int, inp.split(" "))
        except Exception:
            print_("Invalid position. Please choose another position.", success=False)
            continue
        pos = Position(x, y)
        
        # Validate input
        if not (0 <= x < n and 0 <= y < n):
            print_("Invalid position. Please choose another position.", success=False)
            continue
        if play_space.get_from_pos(pos) == SYMBOL.QUEEN:
            print_("Position already occupied, please choose another position.", success=False)
            continue
        
        # Successful placement
        play_space.board[x][y] = SYMBOL.QUEEN
        hist.append(pos)
        
        # Verify winner
        if len(hist) >= n:
            if verify_result(play_space, print_out=False):
                print_(f"You won!\n{play_space.board_str()}", success=True)
                if input("Continue a new game? (Enter for a new game, q to quit instead): ").strip() == 'q':
                    return
                play_space.reset_board()
            else:
                h = hist.pop()
                play_space.board[h.row][h.col] = SYMBOL.BLANK
                print_("You solution did not solve the puzzle. Your last step was undone. Maybe try reworking your solution?", success=False)