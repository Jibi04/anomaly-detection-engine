from rich.console import Console
from anomaly_detection_engine.schemas.dashboard_schema import DashboardMetrics
from anomaly_detection_engine.client.dashboards.layout import layout
from anomaly_detection_engine.sims.translator import dashboard

def main_dash(dashboard: DashboardMetrics, component: str = "main"):
    dash = layout[component](
        state=dashboard,
        status="offline"
    )
    return dash


if __name__ == "__main__":
    console = Console()
    console.print(main_dash(dashboard))

