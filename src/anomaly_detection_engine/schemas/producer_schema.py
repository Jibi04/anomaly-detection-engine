import socket
import time
from pydantic import Field, field_validator
from anomaly_detection_engine.schemas.base import Base
from dataclasses import dataclass

class BaseMetrics(Base):...

class SystemMetrics(Base):
    sequence_id: int
    summary: MetricsSummary
    metrics: MetricsSnapshot
    rates: MetricRates
    timestamp: float = Field(default_factory=time.time)
    hostname: str = Field(default_factory=socket.gethostname)

    @field_validator('rates')
    def update_rates(cls, value: MetricRates):
        cls.metrics.memory.rates = value.memory
        cls.metrics.network.rates = value.network

        return value

class MetricsSummary(Base):
    cpu_percent: float
    virtual_percent: float
    swap_percent: float
    swap_in_rate: float
    swap_out_rate: float
    disk_percent: float
    disk_available: float
    bytes_recv_rate: float
    packets_recv_rate: float

class MetricsSnapshot(Base):
    cpu: CPUMetrics
    network: NetworkIOMetrics
    memory: MemoryMetrics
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
    rates: NetworkRates | None = None

class NetworkRates(BaseMetrics):
    bytes_recv_rate: float
    bytes_sent_rate: float | None = None
    packets_recv_rate: float
    packets_sent_rate: float | None = None

class DiskMetrics(BaseMetrics):
    free: int
    percent: float
    total: int
    used: int

class MemoryMetrics(BaseMetrics):
    virtual: VirtualMemory
    swap: SwapMemory
    rates: MemoryRates | None = None

class MemoryRates(BaseMetrics):
    swap_in_rate: float
    swap_out_rate: float

class MetricRates(BaseMetrics):
    memory: MemoryRates
    network: NetworkRates

class VirtualMemory(BaseMetrics):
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

class SwapMemory(BaseMetrics):
    total: int
    used: int
    free: int
    percent: float
    sin: int
    sout: int
