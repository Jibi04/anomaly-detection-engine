import psutil
import time
import logging
import asyncio
from sse_starlette.event import ServerSentEvent
from anomaly_detection_engine.messages.redis.client import RedisConfig, Redis, producer_config
from anomaly_detection_engine.schemas.producer_schema import (
    SystemMetrics, 
    MetricsSummary, 
    MetricsSnapshot, 
    MetricRates,
    NetworkIOMetrics, 
    NetworkRates,
    MemoryMetrics, 
    MemoryRates,
    VirtualMemory,
    SwapMemory,
    DiskMetrics,
    CPUMetrics, CpuTimes
    )

SLEEP_TIME: float = 0.1

class Producer:
    def __init__(self, event: asyncio.Event, config: RedisConfig = producer_config):
        self.shutdown_event = event
        self.redis_config = config
        self.client = Redis.setup(config)

    def __get_metrics(self) -> MetricsSnapshot:
        """Polls systems metrics from psutil"""

        cpu_percent = psutil.cpu_percent(interval=None)
        virtual_memory = psutil.virtual_memory()._asdict()
        swap_memory = psutil.swap_memory()._asdict()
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
            memory=MemoryMetrics(
                virtual = VirtualMemory(**virtual_memory),
                swap = SwapMemory(**swap_memory)
            ),
            disk=DiskMetrics(**disk)
        )

    @property
    def snapshot(self):
        return self.__get_metrics()

    async def _publish_sse(self, message: SystemMetrics, event_id):
        yield ServerSentEvent(
            id=event_id,
            event="producer",
            data=message
        )

    def _publish(self, message: SystemMetrics, event_id: str) -> None:
        self.client.xadd(
            name=self.redis_config.stream_name,
            fields={
                "payload": message.model_dump_json()
                },
            maxlen=10
        )

    async def collect(self):
        """Filters and Transforms metrics and returns only required snapshot."""
        logger = logging.getLogger("anomaly-engine.producer")

        logger.info("Producer Starting")
        sequence_id = 1
        start_time = time.monotonic()
        net_info_previous = None
        swap_out_previous = 0
        swap_in_previous = 0

        psutil.cpu_percent()
        while not self.shutdown_event.is_set():
            snapshot = self.__get_metrics()
            current_time = time.monotonic()
            elapsed_time = current_time - start_time
            swap_in_current = snapshot.memory.swap.sin
            swap_out_current = snapshot.memory.swap.sout

            swap_out_rate = (swap_in_current - swap_in_previous) / elapsed_time
            swap_in_rate = (swap_out_current - swap_out_previous) / elapsed_time

            swap_in_previous = swap_in_current
            swap_out_previous = swap_out_current


            if net_info_previous is None:
                bytes_recv_rate = 0.0
                packets_recv_rate = 0.0
            else:
                bytes_recv_rate = (snapshot.network.bytes_recv - net_info_previous.bytes_recv) / elapsed_time
                packets_recv_rate = (snapshot.network.packets_recv - net_info_previous.packets_recv) / elapsed_time

                start_time = current_time 
                net_info_previous = snapshot.network

            memory_rates = MemoryRates(swap_in_rate=swap_in_rate, swap_out_rate=swap_out_rate)
            network_rates = NetworkRates(bytes_recv_rate=bytes_recv_rate, packets_recv_rate=packets_recv_rate)

            rates = MetricRates(memory=memory_rates, network=network_rates)
            summary = MetricsSummary(
                cpu_percent=snapshot.cpu.cpu_percent,
                swap_in_rate=rates.memory.swap_in_rate,
                swap_out_rate=rates.memory.swap_out_rate,
                swap_percent=snapshot.memory.swap.percent,
                virtual_percent=snapshot.memory.virtual.percent,
                disk_percent=snapshot.disk.percent,
                disk_available=(snapshot.disk.total - snapshot.disk.used),
                bytes_recv_rate=network_rates.bytes_recv_rate,
                packets_recv_rate=network_rates.packets_recv_rate,
            )

            yield self._publish(
                event_id=str(sequence_id),
                message=SystemMetrics(
                    sequence_id=sequence_id,
                    metrics=snapshot,
                    summary=summary,
                    rates=rates
                )
            )

            await asyncio.sleep(SLEEP_TIME)
            sequence_id += 1
        logger.info("Producer Shutdown")
