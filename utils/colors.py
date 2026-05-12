class Colors:
    """Pygame Colors"""
    BLACK          = (0, 0, 0)
    RED            = (255, 0, 0)
    GREEN          = (0, 255, 0)
    BG             = (242, 189, 118)
    WHITE          = (255, 255, 255)
    LIGHT_YELLOW   = (255, 244, 214)
    WARM_YELLOW    = (255, 216, 137)
    ORANGE         = (255, 154, 60)    
    DEEP_ORANGE    = (216, 122, 47)   
    B_WHITE        = (240, 240, 240)
    B_BLACK        = (130, 85, 51)
    B_BORDER       = (115, 63, 38)
    
    BTN_UNDO       = (50, 150, 255)
    BTN_UNDO_A     = (80, 180, 255)
    BTN_RESET      = (50, 200, 100)
    BTN_RESET_A    = (80, 230, 100)
    BTN_QUIT       = RED
    BTN_QUIT_A     = (250, 60, 60)
    # B_BLACK        = (60, 60, 60)


class TextColor:
    """_summary_
    Some colors for cli printing.
    """
    RESET = "\033[0m"
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    @classmethod
    def color_it(cls, message: str, color: str) -> str:
        return f"{color}{message}{TextColor.RESET}"


def color_success(msg="", success=None) -> str:
    """
    Colors the text.
    
    Args:
        msg (str, optional): String to color. Defaults to "".
        success (Bool, None, optional): True for Success, False for Failed, None for no color. Defaults to None.

    Raises:
        ValueError: Invalid success value.

    Returns:
        str: Colored string
    """
    match success:
        case None:
            return msg
        case True:
            return TextColor.color_it(msg, TextColor.GREEN)
        case False:
            return TextColor.color_it(msg, TextColor.RED)
        case _:
            raise ValueError("No such color.")