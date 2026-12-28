from rich.style import Style
from rich.rule import Rule
import math
import time

bold_dim = Style(dim=True, bold=True)
cyan_dim = Style(dim=True, color="cyan")
bold_green = Style(color="green", bold=True)
bold_red = Style(color="red", bold=True)
bold_yellow = Style(color="yellow", bold=True)
bold_magenta = Style(color="magenta", bold=True)
bold = Style(bold=True)
bold_dim_strike = Style(dim=True, bold=True, strike=True)

rule = lambda text: Rule(text, style=bold_dim)

def get_style_from_status(status: str):
    match status.lower():
        case "normal":
            return bold_green
        case "critical":
            return bold_red
        case "warning":
            return bold_yellow
        case "high":
            return bold_magenta
        case _:
            return bold_dim_strike


def get_style(value):
    if value <= 50:
        return "green"
    elif value <= 75:
        return "yellow"
    else:
        return "red"
    
def progress_bar(completed: int, total: int, width: int = 45):
    size = math.floor((completed / 100) * width) 
    pcg = completed * 100 / total

    completed_string = "*" * size
    pending_string = "=" * (width - size)
    return f"\r{completed_string + pending_string} {pcg}%"


if __name__ == "__main__":
    for i in (10, 18, 25, 47, 50, 63, 75, 82, 92, 100):
        bar = progress_bar(completed=i, total=100)
        print(bar,end="")
        time.sleep(2)

