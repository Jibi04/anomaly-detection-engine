
import redis
import random
import asyncio
from anomaly_detection_engine.schemas.producer_schema import SystemMetrics
from anomaly_detection_engine.messages.redis.client import producer_config, translator_config, Redis, RedisConfig, BLOCK_TIMEOUT, BATCH_SIZE
from anomaly_detection_engine.schemas.translator_schema import MetricsOverview, MetricAssessment, MetricReport, MetricType, MetricStatus

TITLE_MAP = {
    "cpu": "CPU Utilization",
    "memory": "Memory Evaluation",
    "disk": "Disk Capacity",
    "network": "Network Strength"
    }

METRIC_STATUS = [MetricStatus.CRITICAL, MetricStatus.NORMAL, MetricStatus.WARNING]

class Translator:
    def __init__(self, client: redis.Redis, shutdown_event: asyncio.Event, read_config: RedisConfig = producer_config, translate_config: RedisConfig = translator_config):
        self.read_client = client
        self.read_config = read_config
        self.translate_config = translate_config
        self.write_client = Redis.setup(self.translate_config)
        self.shutdown_event = shutdown_event

    def asses_metrics(self, metric: MetricType, overview: SystemMetrics) -> MetricAssessment:
        return MetricAssessment(
            metric=metric,
            is_anomaly=random.choice([True, False]),
            anomaly_score=random.random(),
            context=overview.metrics
        )

    def generate_report(self, overview: SystemMetrics) -> MetricsOverview:
        reports: dict[str, MetricReport] = {}

        for metric in (MetricType.CPU, MetricType.DISK, MetricType.NETWORK, MetricType.MEMORY):
            reports[metric] = MetricReport(
                metric_info=self.asses_metrics(
                    metric,
                    overview
                ),
                title = TITLE_MAP[metric],
                status = random.choice(METRIC_STATUS)
            )

        return MetricsOverview(**reports)

    def translate(self, data) -> None:
        metrics = SystemMetrics.model_validate_json(data)
        report: MetricsOverview = self.generate_report(metrics)
        self.publish(report)

    def publish(self, report: MetricsOverview) -> None:
        self.write_client.xadd(
            name=self.translate_config.stream_name,
            fields={
                "payload": report.model_dump_json()
                },
            id="*",
            maxlen=10
        )

    def shutdown(self) -> None:
        print("shudown signal recieved")
        self.shutdown_event.set()

    async def recieve(self) -> None:
        print("Translator running")
        while not self.shutdown_event.is_set():
            try:
                messages = self.read_client.xreadgroup(
                    groupname=self.read_config.group_name,
                    consumername=self.read_config.worker,
                    streams={self.read_config.stream_name: ">"},
                    block=BLOCK_TIMEOUT
                )

                if not messages:
                    continue
                try:
                    for _, entries in messages:
                        for message_id, fields in entries:
                            self.translate(fields["payload"])

                            self.read_client.xack(
                                self.read_config.stream_name,
                                self.read_config.group_name,
                                message_id
                            )
                except Exception:
                    raise
            except KeyboardInterrupt:
                break
        print("Translator shutdown")
            


