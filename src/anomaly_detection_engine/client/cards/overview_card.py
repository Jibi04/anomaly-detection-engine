from rich.table import Table
from rich.console import Console, Group
from rich.panel import Panel
from rich.text import Text
from rich.box import MINIMAL_DOUBLE_HEAD

from anomaly_detection_engine.schemas.dashboard_schema import DashboardMetrics
from anomaly_detection_engine.sims.translator import dashboard

def overview(event: DashboardMetrics):
    table = Table(
        show_lines=True, 
        show_header=False, 
        expand=True,
        pad_edge=True,
        box=MINIMAL_DOUBLE_HEAD
    )
    table.add_column()
    table.add_column()

    group1 = Group(
        Text("CPU"),
        f"{event.cpu.metric_info.observed_value}%",
        event.cpu.status
    )

    group2 = Group(
        Text("MEMORY"),
        f"{event.memory.metric_info.observed_value}%",
        event.memory.status
    )

    group3 = Group(
        Text("NETWORK"),
        f"{event.network.metric_info.observed_value} MB/s",
        event.network.status
    )

    group4 = Group(
        Text("DISK"),
        f"{event.disk.metric_info.observed_value}%",
        event.disk.status
    )

    table.add_row(group1, group2)
    table.add_row(group3, group4)

    return Panel(table)

if __name__ == "__main__":
    console = Console()
    console.print(
        overview(dashboard)
    )
    
    