from enum import StrEnum

from anomaly_detection_engine.schemas.base import Base
from anomaly_detection_engine.schemas.producer_schema import MetricsSnapshot, BaseMetrics

class MetricStatus(StrEnum):
    WARNING = "warning"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"

class MetricAssessment(Base):
    metric_parent: str
    metric: str
    is_anomaly: bool
    anomaly_score: float
    observed_value: float
    context: MetricsSnapshot

    @property
    def metadata(self) -> BaseMetrics:
        metrics_map = {
            "cpu": self.context.cpu,
            "network": self.context.network,
            "disk": self.context.disk,
            "memory": self.context.memory
        }
        return metrics_map[self.metric_parent]

class MetricReport(Base):
    title: str
    metric_info: MetricAssessment
    status: MetricStatus
    recommendation: str | None = None
    intelligence: str | None = None

class MetricsOverview(Base):
    cpu: MetricReport
    memory: MetricReport
    network: MetricReport
    disk: MetricReport

class MetricType(StrEnum):
    DISK = "disk"
    MEMORY = "memory"
    NETWORK = "network"
    CPU = "cpu"