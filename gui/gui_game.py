import pygame

from gui.pages import choose_difficulty_page, summary_page, start_game
from utils.consts import BASE_WIN_SIZE, GUI_WIN_TITLE, QUEEN_PIC, QUIT_PIC, UNDO_PIC, RESET_PIC, WRONG_PIC

def gui_game() -> None:
    """Runs the GUI game for the N-Queens Problem."""
    SURFACE = pygame.display.set_mode(BASE_WIN_SIZE)
    pygame.display.set_caption(GUI_WIN_TITLE)
    pygame.init()
    
    queen_img = pygame.image.load(QUEEN_PIC).convert_alpha()
    wrong_img = pygame.image.load(WRONG_PIC).convert_alpha()
    undo_img = pygame.image.load(UNDO_PIC).convert_alpha()
    reset_img = pygame.image.load(RESET_PIC).convert_alpha()
    quit_img = pygame.image.load(QUIT_PIC).convert_alpha()
    
    pygame.display.set_icon(queen_img)
    
    while True:
        diff = choose_difficulty_page(SURFACE)
        stats = start_game(SURFACE, diff, queen_img, wrong_img, undo_img, reset_img, quit_img)
        if stats[0] != "q":
            summary_page(SURFACE, stats)