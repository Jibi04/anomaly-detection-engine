import psutil
import time
import logging
import asyncio
from sse_starlette.event import ServerSentEvent
from anomaly_detection_engine.schemas.producer_schema import (
    SystemMetrics, 
    MetricsSummary, 
    MetricsSnapshot, 
    NetworkIOMetrics, 
    VirtualMemoryMetrics, 
    DiskMetrics,
    CPUMetrics, CpuTimes
    )

SLEEP_TIME: float = 0.1

class Producer:
    def __init__(self, event: asyncio.Event):
        self.shutdown_event = event

    def __get_metrics(self) -> MetricsSnapshot:
        """Polls systems metrics from psutil"""

        cpu_percent = psutil.cpu_percent(interval=None)
        memory = psutil.virtual_memory()._asdict()
        network = psutil.net_io_counters()._asdict()
        disk = psutil.disk_usage('/')._asdict()

        cpu_times = CpuTimes(**psutil.cpu_times_percent()._asdict())
        cpu_cores = psutil.getloadavg()
        cpu_percent = psutil.cpu_percent()

        return MetricsSnapshot(
            cpu=CPUMetrics(
                cpu_percent=cpu_percent, 
                per_core_util=cpu_cores, 
                cpu_times_percent=cpu_times
            ),
            network=NetworkIOMetrics(**network),
            memory=VirtualMemoryMetrics(**memory),
            disk=DiskMetrics(**disk)
        )

    @property
    def snapshot(self):
        return self.__get_metrics()

    async def collect(self):
        """Filters and Transforms metrics and returns only required snapshot."""
        logger = logging.getLogger("anomaly-engine.producer")

        logger.info("Producer Starting")
        sequence_id = 1
        start_time = time.monotonic()
        net_info_previous = None

        psutil.cpu_percent()
        while not self.shutdown_event.is_set():
            snapshot = self.__get_metrics()
            current_time = time.monotonic()
            elapsed_time = current_time - start_time
            if net_info_previous is None:
                bytes_recv_rate = 0.0
                packets_recv_rate = 0.0
            else:
                bytes_recv_rate = (snapshot.network.bytes_recv - net_info_previous.bytes_recv) / elapsed_time
                packets_recv_rate = (snapshot.network.packets_recv - net_info_previous.packets_recv) / elapsed_time

                start_time = current_time 
                net_info_previous = snapshot.network

            summary = MetricsSummary(
                cpu_percent=snapshot.cpu.cpu_percent,
                memory_percent=snapshot.memory.percent,
                memory_available=snapshot.memory.available,
                disk_percent=snapshot.disk.percent,
                disk_available=(snapshot.disk.total - snapshot.disk.used),
                bytes_recv_rate=bytes_recv_rate,
                packets_recv_rate=packets_recv_rate,
                context=snapshot
            )

            yield ServerSentEvent(
                event='producer',
                id=str(sequence_id),
                data=SystemMetrics(
                    sequence_id=sequence_id,
                    metrics = summary
                )
            )
            
            await asyncio.sleep(SLEEP_TIME)
            sequence_id += 1
        logger.info("Producer Shutdown")
