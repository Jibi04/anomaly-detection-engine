import asyncio
from anomaly_detection_engine.schemas.translator_schema import (
    MetricReport, 
    MetricsOverview, 
    MetricAssessment, 
    MetricStatus,
)

from anomaly_detection_engine.producer.service import Producer

context = Producer(event=asyncio.Event()).snapshot

cpu = MetricReport(
    title = "CPU-UTILIZATION",
    metric_info=MetricAssessment(
        metric_parent="cpu",
        metric="cpu_percent",
        is_anomaly=False,
        anomaly_score=0.0,
        observed_value=23.0,
        context=context
    ),
    status=MetricStatus.NORMAL,
    recommendation="Turn off the bloody PC",
    intelligence="PC is mad slow everything is on at once snr man."
)

memory = MetricReport(
    title = "Memory Utilization",
    metric_info=MetricAssessment(
        metric_parent="memory",
        metric="memory_percent",
        is_anomaly=True,
        anomaly_score=0.6,
        observed_value=79.0,
        context=context
    ),
    status=MetricStatus.WARNING
)

network = MetricReport(
    title = "Network Performance",
    metric_info=MetricAssessment(
        metric_parent="network",
        metric="bytes_recieved_rate",
        is_anomaly=False,
        anomaly_score=0.0,
        observed_value=3,
        context=context
    ),
    status=MetricStatus.NORMAL
)

disk = MetricReport(
    title = "Disk Utilization",
    metric_info=MetricAssessment(
        metric_parent="disk",
        metric="disk_percent",
        is_anomaly=True,
        anomaly_score=0.7,
        observed_value=93.0,
        context=context
    ),
    status=MetricStatus.CRITICAL
)

dashboard = MetricsOverview(
    cpu=cpu,
    memory=memory,
    network=network,
    disk=disk
)

