from pydantic import BaseModel
from enum import StrEnum

class MetricStatus(StrEnum):
    WARNING = "warning"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"

class MetricState(BaseModel):
    metric: str
    is_anomaly: bool
    anomaly_score: float
    observed_value: float

class TranslatedEvent(BaseModel):
    message: str
    metric_info: MetricState
    status: MetricStatus
    recommendation: str | None = None
    intelligence: str | None = None

class DashboardMetrics(BaseModel):
    cpu: TranslatedEvent
    memory: TranslatedEvent
    network: TranslatedEvent
    disk: TranslatedEvent
