from anomaly_detection_engine.schemas.dashboard_schema import TranslatedEvent, DashboardMetrics, MetricState, MetricStatus

cpu = TranslatedEvent(
    message = "This is a metric Simulation",
    metric_info=MetricState(
        metric="cpu_percent",
        is_anomaly=False,
        anomaly_score=0.0,
        observed_value=23.0
    ),
    status=MetricStatus.NORMAL
)

memory = TranslatedEvent(
    message = "This is a metric Simulation",
    metric_info=MetricState(
        metric="memory",
        is_anomaly=True,
        anomaly_score=0.6,
        observed_value=79.0
    ),
    status=MetricStatus.WARNING
)

network = TranslatedEvent(
    message = "This is a metric Simulation",
    metric_info=MetricState(
        metric="bytes_recieved",
        is_anomaly=False,
        anomaly_score=0.0,
        observed_value=3
    ),
    status=MetricStatus.NORMAL
)

disk = TranslatedEvent(
    message = "This is a metric Simulation",
    metric_info=MetricState(
        metric="disk_percent",
        is_anomaly=True,
        anomaly_score=0.7,
        observed_value=93.0
    ),
    status=MetricStatus.CRITICAL
)

dashboard = DashboardMetrics(
    cpu=cpu,
    memory=memory,
    network=network,
    disk=disk
)