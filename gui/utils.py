import sys
import pygame
from utils.position import Position

"""Some tool functions for the GUI game."""

def end_program() -> None:
    pygame.quit()
    sys.exit()


def translate_pos(mouse_x, mouse_y, board_x, board_y, sq_size, n) -> Position | None:
    col = int((mouse_x - board_x) / sq_size)
    row = int((mouse_y - board_y) / sq_size)
    return Position(row, col) if 0 <= row < n and 0 <= col < n else None


def draw_text(surface, text, font, color, center):
    """Helper to draw centered text."""
    img = font.render(text, True, color)
    rect = img.get_rect(center=center)
    surface.blit(img, rect)
    return rect


def draw_text_left(surface, text, font, color, pos):
    """Draw text left-aligned at pos."""
    img = font.render(text, True, color)
    rect = img.get_rect(topleft=pos)
    surface.blit(img, rect)
