from rich.text import Text
from rich.rule import Rule
from rich.table import Table
from rich.panel import Panel
from rich.console import Group
from rich.box import SIMPLE

from anomaly_detection_engine.client.dashboards.styles import get_style_from_status, bold_dim
from anomaly_detection_engine.schemas.translator_schema import MetricReport

def anomaly_analysis(report: MetricReport, section: str = "Anomaly Analysis"):
    style = get_style_from_status(report.status)
    header = Rule(
        Text(section, style=bold_dim),
        align="center"
    )

    table = Table.grid(expand=True)
    table.add_column()
    table.add_column()

    score = Text(f"Score: {report.metric_info.observed_value:.2f}")
    status = Text(f"Status: {report.status.capitalize()}", style=style)
    observation = Text(f"Observation: {report.intelligence}")
    recommendation = Text(f"Recommendation: {report.recommendation}")

    table.add_row(
        "",
        ""
    )
    table.add_row(
        score,
        status
    )
    table.add_row(
        observation,
        ""
    )
    table.add_row(
        recommendation,
        ""
    )
    renderable = Group(
        header,
        table
    )
    return Panel(renderable, box=SIMPLE)