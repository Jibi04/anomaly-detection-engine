from rich.table import Table
from rich.console import Console
from rich.panel import Panel
from typing import Literal
from datetime import datetime

def header(
        component: str = "system monitor",
        status: Literal["live", "connecting", "offline", ""] = "offline",
        version: str = "v1.0"
):
    table = Table.grid(expand=True)

    table.add_column(justify="left", ratio=1)
    table.add_column(justify="center", ratio=1)
    table.add_column(justify="right", ratio=1)

    match status:
        case "live":
            status_style = "[bold green]"
        case "connecting":
            status_style = "[bold yellow]"
        case "offline":
            status_style = "[bold red]"

    table.add_row(
        f"[bold green]THEODORE",
        "",
        f"{status_style}{status.capitalize()}"
    )

    now = datetime.now().astimezone()
    date = now.strftime("%A, %d %b %Y")

    table.add_row(
        component.upper(),
        date,
        version,
        style="magenta"
    )

    return Panel(table)

if __name__ == "__main__":
    console = Console()
    console.print(header(status="live", component="CPU"))