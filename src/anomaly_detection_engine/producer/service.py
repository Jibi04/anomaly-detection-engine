import psutil
import time
import logging
import asyncio
from anomaly_detection_engine.schemas.metrics_schema import SystemMetrics, Metrics, RawMetrics, NetworkIOMetrics, VirtualMemoryMetrics, DiskMetrics
from sse_starlette.event import ServerSentEvent

SLEEP_TIME: float = 0.1
logger = logging.getLogger("anomaly-engine.producer")

def get_metrics() -> RawMetrics:
    """Polls systems metrics from psutil"""

    cpu_percent = psutil.cpu_percent(interval=None)
    memory = psutil.virtual_memory()._asdict()
    network = psutil.net_io_counters()._asdict()
    disk = psutil.disk_usage('/')._asdict()

    return RawMetrics(
        cpu_percent=cpu_percent,
        network=NetworkIOMetrics(**network),
        memory=VirtualMemoryMetrics(**memory),
        disk=DiskMetrics(**disk)
    )

async def run_producer(shutdown_event: asyncio.Event):
    logger.info("Producer Starting")
    sequence_id = 1
    start_time = time.monotonic()
    net_info_previous = None

    psutil.cpu_percent()
    while not shutdown_event.is_set():
        metrics = get_metrics()
        current_time = time.monotonic()
        elapsed_time = current_time - start_time
        if net_info_previous is None:
            bytes_recv_rate = 0.0
            packets_recv_rate = 0.0
        else:
            bytes_recv_rate = (metrics.network.bytes_recv - net_info_previous.bytes_recv) / elapsed_time
            packets_recv_rate = (metrics.network.packets_recv - net_info_previous.packets_recv) / elapsed_time

            start_time = current_time 
            net_info_previous = metrics.network

        metrics = Metrics(
            cpu_percent=metrics.cpu_percent,
            memory_percent=metrics.memory.percent,
            memory_available=metrics.memory.available,
            disk_percent=metrics.disk.percent,
            disk_available=(metrics.disk.total - metrics.disk.used),
            bytes_recv_rate=bytes_recv_rate,
            packets_recv_rate=packets_recv_rate
        )

        yield ServerSentEvent(
            event='producer',
            id=str(sequence_id),
            data=SystemMetrics(
                sequence_id=sequence_id,
                metrics = metrics
            )
        )
        
        await asyncio.sleep(SLEEP_TIME)
        sequence_id += 1
    logger.info("Producer Shutdown")
