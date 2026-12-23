import time
import socket
from pydantic import BaseModel, Field
from dataclasses import dataclass
from enum import StrEnum

class SystemMetrics(BaseModel):
    timestamp: float = Field(default_factory=time.time)
    hostname: str = Field(default_factory=socket.gethostname)
    metrics: Metrics
    sequence_id: int

class Metrics(BaseModel):
    cpu_percent: float
    memory_percent: float
    memory_available: float
    disk_percent: float
    disk_available: float
    bytes_recv_rate: float
    packets_recv_rate: float

class RawMetrics(BaseModel):
    cpu_percent: float
    network: NetworkIOMetrics
    memory: VirtualMemoryMetrics
    disk: DiskMetrics 

class NetworkIOMetrics(BaseModel):
    bytes_sent: int
    bytes_recv: int
    packets_sent: int
    packets_recv: int
    errin: int
    errout: int
    dropin: int
    dropout: int

class DiskMetrics(BaseModel):
    free: int
    percent: float
    total: int
    used: int

class VirtualMemoryMetrics(BaseModel):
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