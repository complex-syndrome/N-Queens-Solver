import pygame
from enum import Enum

class SYMBOL(Enum):
    """Possible elements for board."""
    QUEEN = True
    BLANK = False

# How print would display the board
SYMBOL_STR_MAP = {
    SYMBOL.BLANK: ".",
    SYMBOL.QUEEN: "Q",
}

DEFAULT_BOARD_SIZE = 8
DEFAULT_MAX_STEPS = 100_000

# Matplotlib graphs path
GRAPH_PATH = "graphs"


# GUI
BASE_WIN_SIZE = (1280, 720)
GUI_WIN_TITLE = "N-Queens Game"
MAX_DIFFICULTY = 4  # Difficulty 1 - 4
DIFFICULTY_BOARD_SIZE: dict[int, int] = {
    1: 4,
    2: 8,
    3: 12,
    4: 16,
}
INVERSE_DIFFICULTY_BOARD_SIZE: dict[int, int] = {}
for k, v in DIFFICULTY_BOARD_SIZE.items():
    INVERSE_DIFFICULTY_BOARD_SIZE[v] = k
DIFFICULTY_TEXT = {
    1: "Easy",
    2: "Medium",
    3: "Hard",
    4: "Very Hard",
}
GAME_FONT = "trebuchetms"
FPS = 60
SUMMARY_PAGE_SLEEP = 3

ASSET_DIR = "assets/"
QUEEN_PIC = ASSET_DIR + "queen.png"
WRONG_PIC = ASSET_DIR + "wrong.png"
UNDO_PIC = ASSET_DIR + "undo.png"
RESET_PIC = ASSET_DIR + "reset.png"
QUIT_PIC = ASSET_DIR + "quit.png"

GUI_AGENT_INTERACTION_RECTS: dict[str, pygame.rect.RectType | None] = {
    'choose_difficulty_right_arrow': None,
    'choose_difficulty_start_game': None,
    'start_game_board_rect': None,
    'summary_page_restart_btn': None,
    'summary_page_quit_btn': None,
}