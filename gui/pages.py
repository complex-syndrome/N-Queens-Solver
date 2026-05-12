import time
import pygame
from gui.utils import draw_text, draw_text_left, end_program, translate_pos
from gui.board import Board
from utils.colors import Colors
from utils.consts import BASE_WIN_SIZE, GAME_FONT, MAX_DIFFICULTY, DIFFICULTY_TEXT, FPS, DIFFICULTY_BOARD_SIZE, GUI_AGENT_INTERACTION_RECTS, SUMMARY_PAGE_SLEEP
from utils.position import Position

"""
All Pages for the GUI.
"""


def start_game(screen: pygame.SurfaceType, difficulty: int, q_img: pygame.SurfaceType, w_img: pygame.SurfaceType, u_img: pygame.SurfaceType, r_img: pygame.SurfaceType, qx_img: pygame.SurfaceType) -> list[str]:
    FONT = pygame.font.SysFont(GAME_FONT, 18, bold=True)
    text_color_fail    = Colors.RED
    text_color_success = Colors.B_BORDER
    text_p = (screen.get_width() // 2, 20)
    
    clock = pygame.time.Clock()
    n = DIFFICULTY_BOARD_SIZE[difficulty]
    board = Board(n)
    
    padding = 50
    board_size = min(BASE_WIN_SIZE) - 2 * padding
    sq_size = board_size / n
    highlights = pygame.Surface((sq_size, sq_size), pygame.SRCALPHA) 
    
    board_x = (screen.get_width() - board_size) // 2
    board_y = (screen.get_height() - board_size) // 2
    border_w = 10
    queen_img = pygame.transform.smoothscale(q_img, (int(sq_size), int(sq_size)))
    
    hover_pos = None
    highlight_color = (255, 255, 0, 50)
    hover_img = queen_img.copy()
    hover_img.set_alpha(120)
    
    attacked_color = (255, 0, 0, 75)
    attacked_size = sq_size // 2
    attacked_img = pygame.transform.smoothscale(w_img, (attacked_size, attacked_size))
    
    btn_pad_x = 40
    btn_pad_y = 40
    btn_gap = 50
    btn_m = 32
    btn_mx= btn_m // 2
    btn_size = 100
    
    reset_img = pygame.transform.smoothscale(r_img, (btn_size, btn_size))
    reset_rect = reset_img.get_rect(bottomright=(screen.get_width() - btn_pad_x, screen.get_height() - btn_pad_y))
    reset_bg = pygame.Rect(reset_rect.x - btn_mx, reset_rect.y - btn_mx, reset_rect.width + btn_m, reset_rect.height + btn_m)
    r_active = False
    
    undo_img = pygame.transform.smoothscale(u_img, (btn_size, btn_size))
    undo_rect  = undo_img.get_rect(bottomright=(screen.get_width() - btn_pad_x, reset_rect.top - btn_gap))
    undo_bg = pygame.Rect(undo_rect.x - btn_mx, undo_rect.y - btn_mx, undo_rect.width + btn_m, undo_rect.height + btn_m)
    u_active = False 
    undo_success = None
    
    quit_size = 20
    quit_img = pygame.transform.smoothscale(qx_img, (quit_size, quit_size))
    quit_rect = quit_img.get_rect(topright=(screen.get_width() - btn_pad_x, btn_pad_y))
    quit_bg = pygame.Rect(quit_rect.x - btn_mx, quit_rect.y - btn_mx, quit_rect.width + btn_m, quit_rect.height + btn_m)
    q_active = False
    
    
    GUI_AGENT_INTERACTION_RECTS['start_game_board_rect'] = pygame.Rect(board_x, board_y, board_size, board_size)
    board.start_timer()
    while True:
        if board.has_n_queens:
            draw_text(screen, "Successfully placed all queens! YOU WON! Loading summary...", FONT, text_color_success, text_p)
            pygame.display.update()
            time.sleep(SUMMARY_PAGE_SLEEP)
            break
        
        mx, my = pygame.mouse.get_pos()
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    end_program()
                    
                case pygame.MOUSEMOTION:  # Hover
                    # Buttons
                    if reset_rect.collidepoint(mx, my):
                        r_active = True
                        continue
                    if undo_rect.collidepoint(mx, my):
                        u_active = True
                        continue
                    if quit_rect.collidepoint(mx, my):
                        q_active = True
                        continue
                    
                    q_active = False
                    r_active = False
                    u_active = False
                    
                    # Board
                    hover_pos = translate_pos(mx, my, board_x, board_y, sq_size, n)
                    if hover_pos in board.queen_list or hover_pos not in board.available_spaces:
                        hover_pos = None
                    
                case pygame.MOUSEBUTTONDOWN:
                    if undo_rect.collidepoint(mx, my):
                        undo_success = board.undo()
                        continue
                    if reset_rect.collidepoint(mx, my):
                        board.reset()
                        continue
                    if quit_rect.collidepoint(mx, my):
                        return ["q"]
                    undo_success = None
                
                case pygame.MOUSEBUTTONUP:
                    hover_pos = translate_pos(mx, my, board_x, board_y, sq_size, n)
                    if hover_pos is not None:
                        board.place_queen(hover_pos)
                        hover_pos = None

        avail = board.available_spaces
        ql = board.queen_list
        # BG
        screen.fill(Colors.BG)

        # Border
        pygame.draw.rect(
            screen, 
            Colors.B_BORDER, 
            (
                board_x - border_w,
                board_y - border_w,
                board_size + 2 * border_w -1,
                board_size + 2 * border_w -1
            ),
            width=border_w
        )
        
        # --- Draw the chessboard ---
        for row in range(n):
            for col in range(n):
                color = Colors.B_WHITE if (row + col) % 2 == 0 else Colors.B_BLACK
                rect = pygame.Rect(
                    board_x + col * sq_size,
                    board_y + row * sq_size,
                    sq_size,
                    sq_size
                )
                pygame.draw.rect(screen, color, rect)
                
                # Attacked spaces
                p = Position(row, col)
                if p not in avail and p not in ql:
                    attacked_rect = pygame.Rect(board_x + col * sq_size, board_y + row * sq_size, sq_size, sq_size) 
                    highlights.fill(attacked_color) 
                    screen.blit(highlights, attacked_rect)
                    screen.blit(attacked_img, (board_x + sq_size // 4 + col * sq_size, board_y + sq_size // 4 + row * sq_size))
                    
        # Queens on board
        for (row, col) in ql:
            screen.blit(queen_img, (board_x + col * sq_size, board_y + row * sq_size))

        # Hover
        if hover_pos is not None:
            highlight_rect = pygame.Rect(board_x + hover_pos.col * sq_size, board_y + hover_pos.row * sq_size, sq_size, sq_size)
            highlights.fill(highlight_color)
            screen.blit(highlights, highlight_rect)
            screen.blit(hover_img, (board_x + hover_pos.col * sq_size, board_y + hover_pos.row * sq_size))
        
        # No solution
        if not avail and not board.has_n_queens:
            draw_text(screen, "There are no steps available and the puzzle is not solved. Try undoing your previous steps or resetting the board.", FONT, text_color_fail, text_p)

        # Undo feedback
        elif undo_success:
            draw_text(screen, "Successfully undone previous step.", FONT, text_color_success, text_p)
        
        elif undo_success is False:
            draw_text(screen, "There are no previous steps to undo.", FONT, text_color_fail, text_p)
            
        # Undo / Reset Buttons
        pygame.draw.rect(screen, Colors.BTN_UNDO_A if u_active else Colors.BTN_UNDO, undo_bg, border_radius=8)
        pygame.draw.rect(screen, Colors.BTN_RESET_A if r_active else Colors.BTN_RESET, reset_bg, border_radius=8)
        pygame.draw.rect(screen, Colors.BTN_QUIT_A if q_active else Colors.BTN_QUIT, quit_bg, border_radius=8)
        screen.blit(undo_img, undo_rect)
        screen.blit(reset_img, reset_rect)
        screen.blit(quit_img, quit_rect)
        
        pygame.display.update()
        clock.tick(FPS)
    
    board.record_elapsed_time()
    return board.stats


def choose_difficulty_page(screen: pygame.SurfaceType) -> int:
    FONT = pygame.font.SysFont(GAME_FONT, 48, bold=True)
    BIG_FONT = pygame.font.SysFont(GAME_FONT, 64, bold=True)
    
    difficulty = 1
    w, h = screen.get_size()
    text_color = Colors.DEEP_ORANGE
    
    percent = lambda x : x // 4 * 3  # 75%
    box_w, box_h = percent(w), percent(h)
    box_x, box_y = (w - box_w) // 2, (h - box_h) // 2
    box_rect = pygame.Rect(box_x, box_y, box_w, box_h)
    
    mid_x = box_rect.centerx
    mid_y = box_rect.centery - 15
    top_y = box_rect.top + 80

    arrow_offset_x  = 250
    arrow_size      = 50
    arrow_thickness = 3
    arrow_hitbox    = 50
    arrow_left_center  = (mid_x - arrow_offset_x, mid_y)
    arrow_right_center = (mid_x + arrow_offset_x, mid_y)
    arrow_color = Colors.DEEP_ORANGE
    
    arrow_l_points = [
        (arrow_left_center[0] + arrow_size, arrow_left_center[1] - arrow_size),
        (arrow_left_center[0] - arrow_size, arrow_left_center[1]),
        (arrow_left_center[0] + arrow_size, arrow_left_center[1] + arrow_size)
    ]
    arrow_l_hover_box = pygame.Rect(arrow_left_center[0] - arrow_hitbox, arrow_left_center[1] - arrow_hitbox, arrow_hitbox * 2, arrow_hitbox * 2)
    arrow_r_points = [
        (arrow_right_center[0] - arrow_size, arrow_right_center[1] - arrow_size),
        (arrow_right_center[0] + arrow_size, arrow_right_center[1]),
        (arrow_right_center[0] - arrow_size, arrow_right_center[1] + arrow_size)
    ]
    arrow_r_hover_box = pygame.Rect(arrow_right_center[0] - arrow_hitbox, arrow_right_center[1] - arrow_hitbox, arrow_hitbox * 2, arrow_hitbox * 2)

    play_rect = pygame.Rect(0, 0, 300, 100)
    play_rect.center = (mid_x, box_rect.bottom - 100)
    
    clock = pygame.time.Clock()
    
    # For providing coordinates for Agent to click
    GUI_AGENT_INTERACTION_RECTS['choose_difficulty_right_arrow'] = arrow_r_hover_box
    GUI_AGENT_INTERACTION_RECTS['choose_difficulty_start_game'] = play_rect
    
    while True:
        # Mouse events
        mx, my = pygame.mouse.get_pos()
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    end_program()
                case pygame.MOUSEBUTTONUP:
                    mx, my = event.pos

                    # Check left arrow
                    if arrow_l_hover_box.collidepoint(mx, my):
                        difficulty = max(1, difficulty-1)

                    # Check right arrow
                    if arrow_r_hover_box.collidepoint(mx, my):
                        difficulty = min(MAX_DIFFICULTY, difficulty+1)

                    # Check Play button
                    if play_rect.collidepoint(mx, my):
                        return difficulty
                    
        # Check hover
        arrow_l_hover = arrow_l_hover_box.collidepoint(mx, my)
        arrow_r_hover = arrow_r_hover_box.collidepoint(mx, my)
        play_hover    = play_rect.collidepoint(mx, my)
        
        # Render
        # Bg
        screen.fill(Colors.LIGHT_YELLOW)

        # Center box
        pygame.draw.rect(screen, Colors.WARM_YELLOW, box_rect, border_radius=20)
        pygame.draw.rect(screen, Colors.DEEP_ORANGE, box_rect, width=3, border_radius=20)

        # Difficulty title and choice
        draw_text(screen, "Choose Your Difficulty", FONT, text_color, (mid_x, top_y))
        draw_text(screen, DIFFICULTY_TEXT[difficulty], BIG_FONT, text_color, (mid_x, mid_y))

        # Arrows
        arrow_l_color = arrow_color if arrow_l_hover and difficulty != 1 else None  
        if arrow_l_color:
            pygame.draw.polygon(screen, arrow_color, arrow_l_points)
        pygame.draw.polygon(screen, arrow_color, arrow_l_points, arrow_thickness)
        arrow_r_color = arrow_color if arrow_r_hover and difficulty != MAX_DIFFICULTY  else None  
        if arrow_r_color:
            pygame.draw.polygon(screen, arrow_r_color, arrow_r_points)
        pygame.draw.polygon(screen, arrow_color, arrow_r_points, arrow_thickness)

        # Play button
        if play_hover:
            btn_fill = Colors.DEEP_ORANGE
            text_fill = Colors.WHITE
        else:
            btn_fill = Colors.LIGHT_YELLOW
            text_fill = text_color
        pygame.draw.rect(screen, btn_fill, play_rect, border_radius=12)
        pygame.draw.rect(screen, text_color, play_rect, width=3, border_radius=12)
        draw_text(screen, "Play", FONT, text_fill, play_rect.center)

        pygame.display.flip()
        clock.tick(FPS)
               
    
def summary_page(screen: pygame.SurfaceType, stats: list[str]) -> None:
    SMOL_FONT = pygame.font.SysFont(GAME_FONT, 24, bold=True)
    MID_FONT = pygame.font.SysFont(GAME_FONT, 36, bold=True)
    BIG_FONT = pygame.font.SysFont(GAME_FONT, 48, bold=True)
    
    w, h = screen.get_size()
    clock = pygame.time.Clock()
    text_color = Colors.DEEP_ORANGE
    
    box_percent = lambda x : x // 4 * 3  # 75%
    box_w, box_h = box_percent(w), box_percent(h)
    box_x, box_y = (w - box_w) // 2, (h - box_h) // 2
    box_rect = pygame.Rect(box_x, box_y, box_w, box_h)
    
    mid_x = box_rect.centerx
    top_y = box_rect.top + 60

    stats_x = box_rect.left + 150
    stats_y = top_y + 60
    
    # Buttons spaced apart
    btn_size = (250, 75)
    btn_sep = 200
    button_y = box_rect.bottom - 75
    quit_rect = pygame.Rect(0, 0, *btn_size)
    quit_rect.center = (mid_x - btn_sep, button_y)
    restart_rect = pygame.Rect(0, 0, *btn_size)
    restart_rect.center = (mid_x + btn_sep, button_y)
    
    # For providing coordinates for Agent to click
    GUI_AGENT_INTERACTION_RECTS['summary_page_quit_btn'] = quit_rect
    GUI_AGENT_INTERACTION_RECTS['summary_page_restart_btn'] = restart_rect
    
    while True:
        # Mouse events
        mx, my = pygame.mouse.get_pos()
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    end_program()
                case pygame.MOUSEBUTTONUP:
                    mx, my = event.pos

                    if quit_rect.collidepoint(mx, my):
                        end_program()
                    
                    if restart_rect.collidepoint(mx, my):
                        return
                    
        restart_hover   = quit_rect.collidepoint(mx, my)
        quit_hover      = restart_rect.collidepoint(mx, my)
        
        # Bg
        screen.fill(Colors.LIGHT_YELLOW)

        # Center box
        pygame.draw.rect(screen, Colors.WARM_YELLOW, box_rect, border_radius=20)
        pygame.draw.rect(screen, Colors.DEEP_ORANGE, box_rect, width=3, border_radius=20)

        # Title
        draw_text(screen, "You Won!", BIG_FONT, text_color, (mid_x, top_y))

        # Stats Header (left aligned)
        draw_text_left(screen, "Stats:", MID_FONT, text_color, (stats_x, stats_y))

        # Stats List (left aligned)
        y = stats_y + 65
        for s in stats:
            draw_text_left(screen, "- " + s, SMOL_FONT, text_color, (stats_x, y))
            y += 48

        # Quit button
        r_fill = Colors.DEEP_ORANGE if restart_hover else Colors.LIGHT_YELLOW
        r_text = Colors.WHITE if restart_hover else text_color
        pygame.draw.rect(screen, r_fill, quit_rect, border_radius=12)
        pygame.draw.rect(screen, text_color, quit_rect, width=3, border_radius=12)
        draw_text(screen, "Quit", MID_FONT, r_text, quit_rect.center)

        # Restart button
        q_fill = Colors.DEEP_ORANGE if quit_hover else Colors.LIGHT_YELLOW
        q_text = Colors.WHITE if quit_hover else text_color
        pygame.draw.rect(screen, q_fill, restart_rect, border_radius=12)
        pygame.draw.rect(screen, text_color, restart_rect, width=3, border_radius=12)
        draw_text(screen, "Restart", MID_FONT, q_text, restart_rect.center)

        pygame.display.flip()
        clock.tick(FPS)