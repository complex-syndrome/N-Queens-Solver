import argparse

from utils.consts import DEFAULT_BOARD_SIZE, DEFAULT_MAX_STEPS
from utils.result import Result

from solves.backtracking_iterative import solve_backtracking_iterative
from solves.backtracking_recursive import solve_backtracking_recursive
from solves.min_conflicts import solve_min_conflicts
from utils.verify import verify_result

"""
A cli app which uses commands to generate results for N-Queens Problem
Try these commands to get started:
uv run main.py -s 8 -a backtracking-it
uv run main.py -s 8 -a backtracking-rc
uv run main.py -s 8 -a min-conflicts

-s      : Board size
-a      : Alogrithm
--help  : Help Page
"""

parser = argparse.ArgumentParser(
    description="Provide solutions for N-Queens."
)

parser.add_argument(
    "-a", "--algorithm",
    choices=["backtracking-it", "backtracking-rc", "min-conflicts"],
    type=str,
    default="min-conflicts",
    help="Choose the algorithm to use"
)

parser.add_argument(
    "-s", "--size",
    type=int,
    default=DEFAULT_BOARD_SIZE,
    help="Specify the board size (default: 8)"
)

parser.add_argument(
    "-m", "--max-steps",
    type=int,
    default=DEFAULT_MAX_STEPS,
    help="Maximum number of steps (if algorithm supports it)"
)

parser.add_argument(
    "--print-output",
    action=argparse.BooleanOptionalAction,
    default=True,
    help="Prints output to stdout (default: True). Use --no-print-output to disable."
)

parser.add_argument(
    "--verify",
    action=argparse.BooleanOptionalAction,
    default=True,
    help="Verify the algorithm's validity (default: True). Use --no-verify to disable."
)

parser.add_argument(
    "--tracemalloc",
    action=argparse.BooleanOptionalAction,
    default=False,
    help="Track the algorithm's memory usage (default: False)"
)

args = parser.parse_args()


def cli_app():
    """
    The cli interface for N-Queens Solution. --help for more info.

    Raises:
        ValueError: Invalid cli argument, just a failsafe in case argparse fails, should not run.
    """
    
    result = Result(args.size)
    
    match args.algorithm:
        case "backtracking-it":
            solve_backtracking_iterative(result, args.tracemalloc)
        case "backtracking-rc":
            solve_backtracking_recursive(result, args.tracemalloc)
        case "min-conflicts":
            solve_min_conflicts(result, args.max_steps, args.print_output, args.tracemalloc)
        case _:
            raise ValueError("No such algorithm exists. Did you type in the wrong command?")
        
    if args.print_output:
        print(result)
        
    if args.verify:
        verify_result(result)