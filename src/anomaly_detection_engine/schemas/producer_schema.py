import socket
import time
from pydantic import Field
from anomaly_detection_engine.schemas.base import Base
from dataclasses import dataclass

class BaseMetrics(Base):...

class SystemMetrics(Base):
    sequence_id: int
    metrics: MetricsSummary
    timestamp: float = Field(default_factory=time.time)
    hostname: str = Field(default_factory=socket.gethostname)

class MetricsSummary(Base):
    cpu_percent: float
    memory_percent: float
    memory_available: float
    disk_percent: float
    disk_available: float
    bytes_recv_rate: float
    packets_recv_rate: float
    context: MetricsSnapshot

class MetricsSnapshot(Base):
    cpu: CPUMetrics
    network: NetworkIOMetrics
    memory: VirtualMemoryMetrics
    disk: DiskMetrics 

class CPUMetrics(BaseMetrics):
    cpu_percent: float
    per_core_util: tuple[float, float, float]
    cpu_times_percent: CpuTimes

@dataclass
class CpuTimes:
    user: float
    system: float
    idle: float
    dpc: float
    interrupt: float

    @property
    def total_usage(self) -> float:
        return 100.0 - self.idle


class NetworkIOMetrics(BaseMetrics):
    bytes_sent: int
    bytes_recv: int
    packets_sent: int
    packets_recv: int
    errin: int
    errout: int
    dropin: int
    dropout: int

class DiskMetrics(BaseMetrics):
    free: int
    percent: float
    total: int
    used: int

class VirtualMemoryMetrics(BaseMetrics):
    total: int
    available: int
    percent: float
    used: int
    free: int
    active: int | None = None
    inactive: int | None = None
    buffers: int | None = None
    cached: int | None = None
    shared: int | None = None
    slab: int | None = None
