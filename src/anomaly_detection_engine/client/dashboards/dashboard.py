from anomaly_detection_engine.schemas.translator_schema import MetricsOverview, MetricType
from anomaly_detection_engine.client.dashboards.layout import layout, EVENT_MAP
from anomaly_detection_engine.schemas.dashboard_schema import ConnectionStatus

def dash(*, overview: MetricsOverview, connection_status: ConnectionStatus, active_metric: MetricType):
    callable_metric = EVENT_MAP.get(active_metric)
    if callable_metric is None:
        raise KeyError(
            f"Unknown / Unregistered event. '{active_metric}'",
            "Register event in the layout module."
            )
    metric_snapshot = callable_metric(overview)
    return layout[active_metric](metric_snapshot, connection_status)
