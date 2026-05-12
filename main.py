from threading import Thread
from utils.result import Result


def test(n=8, track_mem_use=False):
    """
    Usage: python3 file_name.py {board_size_optional_default_8} {track_mem_use_optional_default_False}
    """
    import sys
    from solves.backtracking_iterative import solve_backtracking_iterative
    from solves.backtracking_recursive import solve_backtracking_recursive
    from solves.min_conflicts import solve_min_conflicts
    from utils.verify import verify_result
    
    if len(sys.argv) > 1:
        n = int(sys.argv[1])
    if len(sys.argv) > 2:
        track_mem_use = bool(sys.argv[2])
    
    result = Result(n)
    print("Backtracking Recursive:")
    solve_backtracking_recursive(result, tracemalloc=track_mem_use)
    print(result)
    verify_result(result)
    print("------------------------------------")

    result.reset()
    print("Backtracking Iterative:")
    solve_backtracking_iterative(result, tracemalloc=track_mem_use)
    print(result)
    verify_result(result)
    print("------------------------------------")
    
    result.reset()
    print("Min Conflicts:")
    solve_min_conflicts(result, tracemalloc=track_mem_use)
    print(result)
    verify_result(result)
    print("------------------------------------")
    


def main():
    # test()
    
    # from cli.cli_app import cli_app
    # cli_app()
    # uv run main.py -a backtracking-rc -s 16
    # uv run main.py -a backtracking-it -s 16
    # uv run main.py -a min-conflicts -s 16

    # from cli.tui_game import tui_game
    # tui_game()
    
    # GUI game must be uncommented also to run this
    # from gui.agent import gui_agent
    # agent_t = Thread(target=gui_agent, daemon=True)
    # agent_t.start()
    
    # # GUI game for N-Queens
    from gui.gui_game import gui_game
    gui_game()

    # from utils.graphs import generate_graphs
    # generate_graphs()

if __name__ == "__main__":
    main()


# Run using the commands below for importing modules within subdirs (e.g. testing) if it doesn't work. Don't ask me why.
# a) $env:PYTHONPATH="."; pytest test/test_position.py
# b) py -m test.test_position

# 8 Queens Solution
# . . Q . . . . .
# . . . . . . . Q
# . . . Q . . . .
# . . . . . . Q .
# Q . . . . . . .
# . . . . . Q . .
# . Q . . . . . .
# . . . . Q . . .