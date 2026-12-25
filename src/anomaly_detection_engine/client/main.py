from rich.console import Console

from anomaly_detection_engine.schemas.translator_schema import MetricsOverview, MetricType
from anomaly_detection_engine.schemas.dashboard_schema import ConnectionStatus
from anomaly_detection_engine.client.dashboards.dashboard import dash
from anomaly_detection_engine.sims.translator import dashboard

def main(overview: MetricsOverview, connection_status: ConnectionStatus, active_metric: MetricType):
    return dash(overview=overview, connection_status=connection_status, active_metric=active_metric)

if __name__ == "__main__":
    console = Console()
    console.print(main(dashboard, ConnectionStatus.LIVE, active_metric=MetricType.CPU))
