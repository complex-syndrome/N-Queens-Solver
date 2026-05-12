from utils.colors import color_success

def print_(msg="", success=None, print_out=True) -> None:
    """Print. But with colors and a condition to not print instead

    Args:
        msg (str, optional): The string to print. Defaults to "".
        success (_type_, optional): Determines color of string. Defaults to None.
        print_out (bool, optional): Determine if print or not. Defaults to True.
    """
    if print_out:
        print(color_success(msg, success=success))
                
                
def time_taken_str(time_s: float) -> str:
    """Translate time float generated from time.perf_counter() to a more readable format.

    Args:
        time_s (float): Time from perf_counter

    Returns:
        str: Readable time string
    """
    if time_s < 0.1:
        return f"{time_s * 1000:.4f} milliseconds"
    elif time_s < 1:
        return f"{time_s * 1000:.4f} milliseconds ({time_s:.2f} seconds)"
    elif time_s < 60:
        return f"{time_s:.2f} seconds"
    elif time_s < 3600:
        m, s = divmod(time_s, 60)
        return f"{int(m)} minutes {round(s)} seconds"
    else:
        h, remainder = divmod(time_s, 3600)
        m, s = divmod(remainder, 60)
        return f"{int(h)} hours {int(m)} minutes {round(s)} seconds"
                
                
def mem_usage_str(b: int) -> str:
    """Translate  generated from tracemalloc.get_traced_memory()[1] to a more readable format.

    Args:
        num_bytes (int): Memory usage in bytes.

    Returns:
        str: Readable memory usage
    """
    if b < 1024:
        return f"{b} bytes"
    
    kb = b / 1024
    if kb < 1024:
        return f"{kb:.2f} KB"
    
    mb = kb / 1024
    if mb < 1024:
        return f"{mb:.2f} MB"
    
    gb = mb / 1024
    return f"{gb:.2f} GB"


def avg(arr: list) -> float:
    return sum(arr) / len(arr)


def format_num(msg, fmt: str):
    match fmt:
        case "int":
            return str(int(msg))
        case "float_1":
            return str(round(msg, 1))
        case "float_4":
            return str(round(msg, 4))
        case _:
            raise ValueError("No such formatting.")