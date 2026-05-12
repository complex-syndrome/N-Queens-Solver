from time import perf_counter
import tracemalloc

from utils.consts import SYMBOL_STR_MAP, SYMBOL
from utils.position import Position
from utils.tools import time_taken_str, mem_usage_str
from utils.colors import color_success

class Result:
    def __init__(self, n: int):
        self.n          : int                = Result.is_valid_n(n)
        self.board      : list[list[SYMBOL]] = [[SYMBOL.BLANK for _ in range(n)] for _ in range(n)]
        self.step_count : int                = 0
        self.time_taken : float              = 0
        self.mem_usage  : int                = 0
    
    @property
    def queens(self) -> list[Position]:
        return [
            Position(row, col)  
            for row in range(self.n) for col in range(self.n)
            if self.board[row][col] == SYMBOL.QUEEN
        ]

    @property
    def solved(self) -> bool:
        return len(self.queens) == self.n

    @property
    def timer_started(self) -> bool:
        return self.time_taken != 0
    
    @staticmethod
    def is_valid_n(n: int):
        if n == 2 or n == 3:
            raise ValueError("N should not be 2 or 3, there are no solutions for N-Queens with these sizes.")
        return n
    
    def board_str(self) -> str:
        if self.n > 50:
            return "Board too big to be rendered on CLI."
        display = [[SYMBOL_STR_MAP[SYMBOL.BLANK] for i in range(self.n)] for j in range(self.n)]
        for q in self.queens:
            display[q.row][q.col] = SYMBOL_STR_MAP[SYMBOL.QUEEN]
        return "\n".join(" ".join(row) for row in display)
    
    def print_board(self):
        print(self.board_str())
        
    def get_from_pos(self, pos: Position) -> SYMBOL:
        """
        Translate board's value from given Position.
        
        Args:
            pos (Position): The value's position

        Returns:
            SYMBOL: The value
        """
        return self.board[pos.row][pos.col]
    
    def map_idx_column(self, arr: list[int], map_to=SYMBOL.QUEEN):
        """
        Given a list of integers, map some value to the positions (row, col) == (index, value) on its board.
        [1, 4, 3] => [(0, 1), (1, 4), (2, 3)]

        Args:
            arr (list[int]): _description_
            map_to (_type_, optional): _description_. Defaults to SYMBOL.QUEEN.
        """
        for row, col in enumerate(arr):
            self.board[row][col] = map_to
            
    def map_pos_list(self, arr: list[Position], map_to=SYMBOL.QUEEN):
        """
        Given a position list like [Pos1, Pos2...], map some value to the positions on its board.

        Args:
            arr (list[Position]): The list of positions
            map_to (SYMBOL, optional): The value to map to the board. Defaults to SYMBOL.QUEEN.
        """
        for row, col in arr:
            self.board[row][col] = map_to
            
    def start_mem(self):
        """Starts recording memory usage. obj.record_mem_usage() to record time."""
        self.mem_usage = 0
        tracemalloc.start()

    def start_timer(self):
        """Starts the timer. obj.record_elapsed_time() to record time."""
        self.time_taken = perf_counter()

    def record_elapsed_time(self):
        """Records time since obj.start_timer() has ran."""
        self.time_taken = perf_counter() - self.time_taken 

    def record_mem_usage(self):
        """Records memory usage since obj.start_mem() has ran."""
        self.mem_usage = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        
    def step(self):
        """
        Adds the step_count of result by 1.
        Its best to place it whenever you attempt to check if a position is valid, 
        not when placing your queen on the board.
        """
        self.step_count += 1
    
    def reset_board(self):
        """Resets every element in its board to blank"""
        for row in range(self.n):
            for col in range(self.n):
                self.board[row][col] = SYMBOL.BLANK
    
    def reset_time(self):
        self.time_taken = 0

    def reset_mem(self):
        self.mem_usage = 0
        
    def reset_step(self):
        self.step_count = 0
        
    def reset(self):
        """Resets the result"""
        self.reset_board()
        self.reset_time()
        self.reset_mem()
        self.reset_step()
        
    def __str__(self) -> str:
        if not self.solved:
            return color_success("[FAILED] Solution for board not found.", success=False)
        return \
            f"Board:\n{self.board_str()}\n" \
            f"\nQueens: {self.queens}" \
            f"\nSize: {self.n}" \
            f"\nCompleted in: {self.step_count} steps" \
            f"\nTime taken: {time_taken_str(self.time_taken)}" \
            f"\nMemory Usage: {
                "Unrecorded (Use parameter tracemalloc=True to record memory usage, but beware that it affects algorithm performance.)" 
                if self.mem_usage == 0 else mem_usage_str(self.mem_usage)
            }"