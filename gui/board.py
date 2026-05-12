from time import perf_counter

from utils.consts import SYMBOL, DIFFICULTY_TEXT, INVERSE_DIFFICULTY_BOARD_SIZE
from utils.position import Position
from utils.tools import time_taken_str

"""
The board for the GUI game. 
Looks similar to Result but it serves more as a user playable area.
"""

class Board:
    def __init__(self, n: int):
        self.n          : int                = Board.is_valid_n(n)
        self.board      : list[list[SYMBOL]] = [[SYMBOL.BLANK for _ in range(n)] for _ in range(n)]
        self.step_count : int                = 0
        self.time_taken : float              = 0
        self.queen_list : list[Position]     = []
        self.undo_count : int                = 0
    
    @property
    def has_n_queens(self):
        return len(self.queen_list) == self.n

    @property 
    def available_spaces(self) -> list[Position]:
        spaces = []
        for r in range(self.n):
            for c in range(self.n):
                if any((q.row == r and q.col == c) for q in self.queen_list):
                    continue
                if not any(r == q.row or c == q.col or abs(r - q.row) == abs(c - q.col) for q in self.queen_list):
                    spaces.append(Position(r, c))
        return spaces
    
    @property
    def stats(self) -> list[str]:
        return [
            f"Difficulty: {DIFFICULTY_TEXT[INVERSE_DIFFICULTY_BOARD_SIZE[self.n]]} (Size {self.n})",
            f"Steps used: {self.step_count}",
            f"Undos used: {self.undo_count}",      
            f"Time taken: {time_taken_str(self.time_taken)}",
        ]
    
    @staticmethod
    def is_valid_n(n: int):
        if n == 2 or n == 3:
            raise ValueError("N should not be 2 or 3, there are no solutions for N-Queens with these sizes.")
        return n
    
    def get_from_pos(self, pos: Position) -> SYMBOL:
        """
        Translate board's value from given Position.
        
        Args:
            pos (Position): The value's position

        Returns:
            SYMBOL: The value
        """
        return self.board[pos.row][pos.col]
            
    def place_queen(self, pos: Position) -> bool:
        """Places the queen down on board
        Args:
            pos (Position): The position to place
        """
        if self.get_from_pos(pos) != SYMBOL.QUEEN and pos in self.available_spaces:
            self.board[pos.row][pos.col] = SYMBOL.QUEEN
            self.queen_list.append(pos)
            self.step_count += 1
            return True
        else:
            return False
            
    def start_timer(self):
        """Starts the timer. obj.record_elapsed_time() to record time."""
        self.time_taken = perf_counter()

    def record_elapsed_time(self):
        """Records time since obj.start_timer() has ran."""
        self.time_taken = perf_counter() - self.time_taken 
        
    def step(self):
        self.step_count += 1
    
    def reset(self):
        """Resets the board"""
        for row in range(self.n):
            for col in range(self.n):
                self.board[row][col] = SYMBOL.BLANK
        self.undo_count += len(self.queen_list)
        self.queen_list = []
        
    def undo(self) -> bool:
        if self.queen_list:
            pos = self.queen_list.pop()
            self.board[pos.row][pos.col] = SYMBOL.BLANK
            self.undo_count += 1
            return True
        else:
            return False
