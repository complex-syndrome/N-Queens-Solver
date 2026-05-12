from pathlib import Path
from typing import Callable

import matplotlib.pyplot as plt
from adjustText import adjust_text
from alive_progress import alive_bar

from utils.consts import GRAPH_PATH
from utils.result import Result
from utils.tools import avg, format_num
from solves.backtracking_iterative import solve_backtracking_iterative
from solves.backtracking_recursive import solve_backtracking_recursive
from solves.min_conflicts import solve_min_conflicts

mc = "mc"
bi = "bi"
br = "br"

def generate_graphs(max_n=20, avg_iterations=10) -> None:
    """Generate graphs for algorithms

    Args:
        max_n (int, optional): Max board size to benchmark until. Defaults to 20.
        avg_iterations (int, optional): Average iterations to benchmark an algorithm for. Defaults to 10.

    Returns:
        Graph images in GRAPH_PATH.
    """
    p = Path(GRAPH_PATH)
    p.mkdir(exist_ok=True)    
    def average_run_benchmarks(n: int, fn: Callable) -> tuple[float, float, float]:
        """Average multiple run result benchmarks

        Args:
            n (int): Board size
            fn (function): Algorithm to use

        Returns:
            tuple[float, float, float]: Step Count, Time Taken, Memory Usage (All averaged based on {avg_iterations} runs)
        """
        s, t, m = [], [], []
        with alive_bar(avg_iterations*2) as bar:
            for _ in range(avg_iterations):
                r = Result(n)
                fn(r, tracemalloc=False)  # Tracemalloc affects execution time, so remove its effects first
                s.append(r.step_count)
                t.append(r.time_taken)
                bar()
                
            for _ in range(avg_iterations):
                r = Result(n)
                fn(r, tracemalloc=True)
                m.append(r.mem_usage)
                bar()
                
        return (avg(s), avg(t), avg(m)) 
    
    ns = []
    results = {
        mc: [],  # min conflicts
        bi: [],  # backtracking iterative
        br: [],  # backtracking recursive
    }
    for n in range(4, max_n+1):
        print(f"Comparing algorithms for board size: {n}")
        ns.append(n)
        results[mc].append(average_run_benchmarks(n, solve_min_conflicts))
        results[bi].append(average_run_benchmarks(n, solve_backtracking_iterative))
        results[br].append(average_run_benchmarks(n, solve_backtracking_recursive))
    plot_graphs(ns, results, p)



def plot_graphs(board_sizes: list[int], results: dict[str, list[tuple[float, float, float]]], output: Path) -> None:
    steps_mc, time_mc, mem_mc  = map(list, zip(*results[mc]))
    steps_bi, time_bi, mem_bi  = map(list, zip(*results[bi]))
    steps_br, time_br, mem_br  = map(list, zip(*results[br]))

    def plot(title, y_label, rmc, rbi, rbr, outfile: Path, log_scale=False, fmt="int"):
        plt.figure(figsize=(14, 10))
        if log_scale:
            plt.yscale("log")

        plt.grid(True, which="both", linestyle="--", alpha=0.5)

        # Plot curves
        lmc, = plt.plot(board_sizes, rmc, marker='o', label="Min Conflicts")
        lbi, = plt.plot(board_sizes, rbi, marker='s', label="Backtracking (Iterative)")
        lbr, = plt.plot(board_sizes, rbr, marker='^', label="Backtracking (Recursive)")

        # Annotate points nicely and prevent overlaps
        texts = []
        for x, y in zip(board_sizes, rmc):
            texts.append(plt.text(x, y, format_num(y, fmt), color=lmc.get_color()))
        for x, y in zip(board_sizes, rbi):
            texts.append(plt.text(x, y, format_num(y, fmt), color=lbi.get_color()))
        for x, y in zip(board_sizes, rbr):
            texts.append(plt.text(x, y, format_num(y, fmt), color=lbr.get_color()))
        adjust_text(texts, expand_points=(10, 10), expand_text=(2, 2))

        plt.title(title)
        plt.xlabel("Board Size (N)")
        plt.ylabel(y_label)
        plt.legend()
        
        plt.savefig(outfile)
        plt.close()
        
    plot(
        "Step Count (Linear)", "Step Count",
        steps_mc, steps_bi, steps_br,
        output / "step_count_comparison.png",
        fmt="int"
    )
    plot(
        "Time Taken (Linear)", "Time (sec)",
        time_mc, time_bi, time_br,
        output / "time_comparison.png",
        fmt="float_4"
    )
    plot(
        "Memory Usage (Linear)", "Memory (bytes)",
        mem_mc, mem_bi, mem_br,
        output / "memory_usage_comparison.png",
        fmt="float_1"
    )
    plot(
        "Step Count (Log)", "Step Count",
        steps_mc, steps_bi, steps_br,
        output / "step_count_comparison_logarithmic.png",
        log_scale=True,
        fmt="int"
    )
    plot(
        "Time Taken (Log)", "Time (sec)",
        time_mc, time_bi, time_br,
        output / "time_comparison_logarithmic.png",
        log_scale=True,
        fmt="float_4"
    )
    plot(
        "Memory Usage (Log)", "Memory (bytes)",
        mem_mc, mem_bi, mem_br,
        output / "memory_usage_comparison_logarithmic.png",
        log_scale=True,
        fmt="float_1"
    )
