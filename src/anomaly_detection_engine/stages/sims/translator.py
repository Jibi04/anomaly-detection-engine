import random
from anomaly_detection_engine.schemas.translator_schema import MetricsOverview, MetricReport, MetricType, MetricAssessment, MetricStatus
from anomaly_detection_engine.stages.sims import producer_queue, translator_queue

METRICS = [MetricType.CPU, MetricType.NETWORK, MetricType.MEMORY, MetricType.DISK]
class Translator:
    async def translate(self) -> None:
        print("Translator Running.")
        while True:
            try:
                self.sys_metrics = await producer_queue.get()
                self.context = self.sys_metrics.metrics
                metrics_overview = self.__translate_metric_numbers()
                await translator_queue.put(metrics_overview)
            except KeyboardInterrupt:
                break
        print("Translator Shutdown")

    def generate_report(self, metric: MetricType) -> MetricReport:
        title = TITLE_MAP.get(metric, "")
        metric_info = self.__algorithm_response(metric=metric)
        status = random.choice([MetricStatus.CRITICAL, MetricStatus.NORMAL, MetricStatus.WARNING, MetricStatus.HIGH])
        return MetricReport(title=title, metric_info=metric_info, status=status)
    
    def __translate_metric_numbers(self):
        generated_report = {}
        for metric in METRICS:
            generated_report[metric] = self.generate_report(metric)
        return MetricsOverview(**generated_report)

    def __algorithm_response(self, metric: MetricType) -> MetricAssessment:
        return MetricAssessment(
            metric=metric,
            context=self.context,
            **algorithm_response()
        )

algorithm_response = lambda: {
        "is_anomaly": random.choice([True, False]),
        "anomaly_score": random.randint(1, 10),
    }

TITLE_MAP = {
    "cpu": "CPU Utilization",
    "memory": "Memory Evaluation",
    "Disk": "Disk Capacity",
    "network": "Network Strength"
    }
