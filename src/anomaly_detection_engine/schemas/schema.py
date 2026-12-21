import time
import socket
from pydantic import BaseModel, Field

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
