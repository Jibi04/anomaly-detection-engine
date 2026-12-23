from rich.table import Table
from rich.console import Console
from rich.panel import Panel

def footer(active_metric: str | None = None):
    table = Table.grid(expand=True)

    table.add_column()
    table.add_column()
    table.add_column()
    table.add_column()

    match active_metric:
        case "cpu":
            row1 = ["[bold yellow][1] CPU [/]", "[2] MEMORY ", "[3] NETWORK ", "[4] DISK"]
        case "memory":
            row1 = ["[1] CPU", "[bold yellow][2] MEMORY[/]", "[3] NETWORK", "[4] DISK"]
        case "network":
            row1 = ["[1] CPU", "[2] MEMORY", "[bold yellow][3] NETWORK[/]", "[4] DISK"]
        case "disk":
            row1 = ["[1] CPU", "[2] MEMORY", "[3] NETWORK", "[bold yellow][4] DISK[/]"]
        case _:
            row1 = ["[1] CPU", "[2] MEMORY", "[3] NETWORK", "[4] DISK"]

    table.add_row(*row1)
    table.add_row("[↑] previous ", "[↓] next ", "[R] refresh ", "[Q] Quit")
    return Panel(table)

if __name__ == "__main__":
    console = Console()
    console.print(footer(active_metric="disk"))