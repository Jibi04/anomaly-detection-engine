import psutil
import time
import asyncio
from anomaly_detection_engine.schemas.schema import SystemMetrics, Metrics
from sse_starlette.event import ServerSentEvent

SLEEP_TIME: float = 0.1

async def get_metrics(shutdown_event: asyncio.Event):
    """Polls systems metrics from psutil"""
    cpu_percent = psutil.cpu_percent(interval=None)
    net_previous = None
    start_time = time.monotonic()
    sequence_id = 0

    while not shutdown_event.is_set():
        sequence_id += 1

        cpu_percent = psutil.cpu_percent(interval=None)
        memory = psutil.virtual_memory()
        memory_percent = memory.percent
        memory_available = memory.available
        disk = psutil.disk_usage('/')
        disk_percent = disk.percent
        disk_available = disk.free

        net_current = psutil.net_io_counters()
        if net_previous is None:
            bytes_recv_rate = 0.0
            packets_recv_rate = 0.0
        else:
        
            bytes_recv_diff = net_current.bytes_recv - net_previous.bytes_recv
            packets_recv_diff = net_current.packets_recv - net_previous.packets_recv

            current_time = time.monotonic()
            elapsed_time = current_time - start_time
            bytes_recv_rate = bytes_recv_diff / elapsed_time
            packets_recv_rate = packets_recv_diff / elapsed_time
            net_previous = net_current
            start_time = current_time

        metrics = Metrics(
            cpu_percent=cpu_percent,
            memory_percent=memory_percent,
            memory_available=memory_available,
            disk_percent=disk_percent,
            disk_available=disk_available,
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
