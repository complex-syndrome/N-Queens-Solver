class Position:
    """The 2d coordinates for board. Supports many arithmetic capabilities and helper functions."""
    
    def __init__(self, row: int, col: int) -> None:
        self.row, self.col = row, col

    @property
    def tuple(self) -> tuple[int, int]:
        return (self.row, self.col)

    def copy(self):
        return Position(self.row, self.col)

    def __eq__(self, other):
        if isinstance(other, Position):
            return self.row == other.row and self.col == other.col
        return NotImplemented
    
    def __add__(self, other):
        if isinstance(other, Position):
            return Position(self.row + other.row, self.col + other.col)
        elif isinstance(other, int):
            return Position(self.row + other, self.col + other)
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __iadd__(self, other):
        if isinstance(other, Position):
            self.row += other.row
            self.col += other.col
        elif isinstance(other, int):
            self.row += other
            self.col += other
        else:
            return NotImplemented
        return self
    
    def __sub__(self, other):
        if isinstance(other, Position):
            return Position(self.row - other.row, self.col - other.col)
        elif isinstance(other, int):
            return Position(self.row - other, self.col - other)
        return NotImplemented

    def __rsub__(self, other):
        if isinstance(other, Position):
            return Position(other.row - self.row, other.col - self.col)
        elif isinstance(other, int):
            return Position(other - self.row, other - self.col)
        return NotImplemented

    def __isub__(self, other):
        if isinstance(other, Position):
            self.row -= other.row
            self.col -= other.col
        elif isinstance(other, int):
            self.row -= other
            self.col -= other
        else:
            return NotImplemented
        return self

    def __mul__(self, other):
        if isinstance(other, Position):
            return Position(self.row * other.row, self.col * other.col)
        if isinstance(other, int):
            return Position(self.row * other, self.col * other)
        return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)

    def __floordiv__(self, other):
        if isinstance(other, Position):
            return Position(self.row // other.row, self.col // other.col)
        if isinstance(other, int):
            return Position(self.row // other, self.col // other)
        return NotImplemented

    def __mod__(self, other):
        if isinstance(other, int):
            return Position(self.row % other, self.col % other)
        return NotImplemented

    def __iter__(self):
        yield self.row
        yield self.col
        
    def __lt__(self, other):  # <
        if isinstance(other, Position):
            return (self.row, self.col) < (other.row, other.col)
        elif isinstance(other, int):
            return (self.row, self.col) < (other, other)
        return NotImplemented

    def __le__(self, other):  # <=
        if isinstance(other, Position):
            return (self.row, self.col) <= (other.row, other.col)
        elif isinstance(other, int):
            return (self.row, self.col) <= (other, other)
        return NotImplemented

    def __gt__(self, other):  # >
        if isinstance(other, Position):
            return (self.row, self.col) > (other.row, other.col)
        elif isinstance(other, int):
            return (self.row, self.col) > (other, other)
        return NotImplemented

    def __ge__(self, other):  # >=
        if isinstance(other, Position):
            return (self.row, self.col) >= (other.row, other.col)
        elif isinstance(other, int):
            return (self.row, self.col) >= (other, other)
        return NotImplemented

    def __repr__(self):
        return f"({self.row}, {self.col})"
    
    def __str__(self) -> str:
        return self.__repr__()