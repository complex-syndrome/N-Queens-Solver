import pygame
import pygetwindow as gw
import pyautogui as pag
import time

from utils.consts import GUI_WIN_TITLE, GUI_AGENT_INTERACTION_RECTS, DIFFICULTY_BOARD_SIZE, MAX_DIFFICULTY, SUMMARY_PAGE_SLEEP
from utils.position import Position
from utils.result import Result

from solves.backtracking_iterative import solve_backtracking_iterative
from solves.min_conflicts import solve_min_conflicts

def gui_agent():
    """Controls your mouse to play the GUI game. Make sure that gui_game is also running. Don't move your mouse."""
    print("Waiting for window...")
    win = wait_for_window(GUI_WIN_TITLE)

    for i in range(MAX_DIFFICULTY):
        # Generate the answer for n-queens with board size n first
        n = i+1

        r = Result(DIFFICULTY_BOARD_SIZE[n])
        solve_result(r)
        queens = r.queens

        # Choose difficulty and start the game
        for _ in range(i):
            click_rect_in_win(win, GUI_AGENT_INTERACTION_RECTS['choose_difficulty_right_arrow'], 25)
        click_rect_in_win(win, GUI_AGENT_INTERACTION_RECTS['choose_difficulty_start_game'], 10)
        time.sleep(1)
        
        # Complete the Game
        board_rect = GUI_AGENT_INTERACTION_RECTS['start_game_board_rect']
        assert board_rect is not None
        for q in queens:
            click_board_cell(win, board_rect, q, r.n)
        time.sleep(SUMMARY_PAGE_SLEEP + 1)
        
        # Click Restart / Quit
        if n < MAX_DIFFICULTY:
            click_rect_in_win(win, GUI_AGENT_INTERACTION_RECTS['summary_page_restart_btn'])
        else:
            click_rect_in_win(win, GUI_AGENT_INTERACTION_RECTS['summary_page_quit_btn'])
            return
        

def wait_for_window(title: str, timeout=10):
    start = time.time()
    while time.time() - start < timeout:
        windows = gw.getWindowsWithTitle(title)
        if windows:
            return windows[0]
        time.sleep(0.1)
    raise TimeoutError(f"Window with title '{title}' did not appear")


def solve_result(result: Result) -> None:
    solve_min_conflicts(result, print_out=False)
    if not result.solved:
        result.reset()
        solve_backtracking_iterative(result)
        if not result.solved:  # Not possible but for failsafe
            raise ValueError(f"Board {result.n} can't be solved.")
        
        
def click_rect_in_win(win, rect: pygame.rect.RectType | None, dx=10):
    if rect is None:
        raise ValueError("Could not get rect. Maybe add time.sleep() to wait?")
    win.activate()
    wx, wy = win.left, win.top
    pag.moveTo(wx + rect.centerx - dx, wy + rect.centery + dx)
    time.sleep(.5)
    pag.click()
    time.sleep(.5)

    
def click_board_cell(win, board_rect: pygame.rect.RectType, pos: Position, n: int):
    win.activate()
    wx, wy = win.left, win.top + 25

    cell_w = board_rect.width  / n
    cell_h = board_rect.height / n

    x = wx + (board_rect.left + pos.col * cell_w + cell_w / 2)
    y = wy + (board_rect.top  + pos.row * cell_h + cell_h / 2)

    pag.moveTo(x, y)
    time.sleep(.5)
    pag.click()
    time.sleep(.5)