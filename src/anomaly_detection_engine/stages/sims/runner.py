import random
from anomaly_detection_engine.schemas.producer_schema import SystemMetrics
from anomaly_detection_engine.schemas.translator_schema import MetricType
from anomaly_detection_engine.schemas.dashboard_schema import ConnectionStatus
from anomaly_detection_engine.client.dashboards.layout import EVENT_MAP
from anomaly_detection_engine.client.dashboards.dashboard import main

def runner(metrics: SystemMetrics) -> None:
    status = random.choice([ConnectionStatus.LIVE, ConnectionStatus.CONNECTING, ConnectionStatus.OFFLINE])
    active_metric = random.choice([MetricType.MEMORY, MetricType.CPU])

    main(
        overview=metrics,
        connection_status=status,
        active_metric=active_metric
    )