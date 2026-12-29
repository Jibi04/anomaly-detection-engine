from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.box import SIMPLE
from rich.console import Group
from anomaly_detection_engine.stages.consumer.ui.dashboards.metrics.references import metadata
from anomaly_detection_engine.stages.consumer.ui.dashboards.styles import bold_dim, cyan_dim, bold
from anomaly_detection_engine.infrastructure.types import RenderableType
from anomaly_detection_engine.schemas.translator_schema import MetricType

def summary_card(
        metric_type: MetricType,
        renderable: RenderableType
    ):
    metric_ref = metadata[metric_type]
    supporting = ", ".join(metric_ref.get("supporting", []))
    title = metric_ref.get("title", "").capitalize()
    engine = metric_ref.get("engine", "").capitalize()

    table = Table.grid(expand=True)

    table.add_column()
    table.add_column()

    table.add_row(
        Text(metric_type.upper(), style=bold),
        Panel(engine, expand=False, style=cyan_dim)
    )

    table.add_row(
        Group(
            Text("" + title),
            Text(f"Supporting: {supporting}", style=bold_dim)
        ),
        renderable
    )

    return Panel(table, box=SIMPLE)

def summary_card1(
    metric: str, 
    renderable: RenderableType
):...