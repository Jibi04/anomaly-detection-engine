from rich.box import SIMPLE
from rich.text import Text
from rich.table import Table
from rich.panel import Panel
from rich.rule import Rule
from rich.console import Console, Group
from anomaly_detection_engine.client.cards.summary_card import summary_card
from anomaly_detection_engine.client.cards.anomaly_card import anomaly_analysis
from anomaly_detection_engine.sims.translator import dashboard
from anomaly_detection_engine.schemas.translator_schema import MetricReport
from anomaly_detection_engine.client.dashboards.styles import bold, cyan_dim, get_style_from_status, bold_dim
from anomaly_detection_engine.client.dashboards.metrics.references import metadata


append_pcg = lambda core: f"{core:.2f}%"

def cpu_overview(snapshot: MetricReport):
    cores_percent: tuple[float] = snapshot.metric_info.metadata.per_core_util

    metrics = []
    for i, pcg in enumerate(cores_percent):
        metrics.append(f"C{i}: {pcg}%")
    metrics_report = Group(*metrics)

    return summary_card(metric="cpu", renderable=metrics_report)

def cpu_utilization(snapshot: MetricReport, section: str = "CPU Performance") -> Panel:
    header = Rule(
        Text(section, style=bold_dim),
        align="center"
        )
    table = Table.grid(expand=True)
    table.add_column()
    table.add_column()
    table.add_column()
    table.add_column()

    cpu_context = snapshot.metric_info.metadata.cpu_times_percent
    status = snapshot.status.upper()
    style = get_style_from_status(status)

    table.add_row(
        Text(snapshot.title.capitalize(), style=style),
        "",
        "",
        Text(status, style=style),
        )
    table.add_row(
        "\nTotal Usage",
        "\nUser",
        "\nSystem",
        "\nIdle"
    )
    table.add_row(
        Text(f"{cpu_context.total_usage}%"),
        Text(f"{cpu_context.user}%"),
        Text(f"{cpu_context.system}%"),
        Text(f"{cpu_context.idle}%")
    )
    renderable = Group(
        header,
        table
    )
    return Panel(renderable, box=SIMPLE)

def cpu_breakdown(snapshot: MetricReport, title: str = "Per-core Utilization", section: str = "CPU Breakdown") -> Panel:
    style = get_style_from_status(snapshot.status)
    section_title = Text(
        title,
        justify="left",
        style=style
    )
    section_title.append("\n")
    
    header = Rule(
        Text(section, style=bold_dim, justify="left"),
        align="center"
        )
    
    table = Table.grid(expand=True)
    cpu_cores = snapshot.metric_info.metadata.per_core_util
    for  _ in range(len(cpu_cores)):
        table.add_column()

    cores_count = []
    blank_row = []
    for i, pcg in enumerate(cpu_cores):
        cores_count.append(f"Core {i}")
        blank_row.append("")


    table.add_row(*cores_count)
    # table.add_row(*blank_row)
    table.add_row(
        *list(
            map(append_pcg, cpu_cores)
        )
    )

    renderable = Group(
        header,
        section_title,
        table
    )
    return Panel(renderable, box=SIMPLE)


def cpu_main(snapshot: MetricReport) -> Panel:
    renderable = Group(
        cpu_utilization(snapshot),
        cpu_breakdown(snapshot),
        anomaly_analysis(snapshot)
    )
    return Panel(renderable, box=SIMPLE)


if __name__ == "__main__":
    console = Console()
    # console.print(cpu_overview(dashboard.cpu))
    # console.print(cpu_utilization(dashboard.cpu))
    # console.print(cpu_breakdown(dashboard.cpu))
    # console.print(anomaly_analysis(dashboard.cpu))

    console.print(cpu_main(dashboard.cpu))
