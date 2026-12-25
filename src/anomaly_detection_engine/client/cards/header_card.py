from rich.table import Table
from rich.console import Console
from rich.panel import Panel
from typing import Literal
from datetime import datetime
from anomaly_detection_engine.schemas.dashboard_schema import ConnectionStatus

def header(
        active_layer: str,
        connection_status: ConnectionStatus,
        version: str = "v1.0"
):
    table = Table.grid(expand=True)

    table.add_column(justify="left", ratio=1)
    table.add_column(justify="center", ratio=1)
    table.add_column(justify="right", ratio=1)

    match connection_status:
        case "live":
            status_style = "[bold green]"
        case "connecting":
            status_style = "[bold yellow]"
        case "offline":
            status_style = "[bold red]"

    table.add_row(
        f"[bold green]THEODORE",
        "",
        f"{status_style}{connection_status.capitalize()}"
    )

    now = datetime.now().astimezone()
    date = now.strftime("%A, %d %b %Y")

    table.add_row(
        active_layer.upper(),
        date,
        version,
        style="magenta"
    )

    return Panel(table)

if __name__ == "__main__":
    console = Console()
    console.print(header(connection_status=ConnectionStatus.LIVE, active_layer="CPU"))