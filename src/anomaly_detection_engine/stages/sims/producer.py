import asyncio
from anomaly_detection_engine.stages.producer.service import Producer
from anomaly_detection_engine.schemas.producer_schema import SystemMetrics
from anomaly_detection_engine.stages.sims import producer_queue

class ProducerSim(Producer):
    def __init__(self, event: asyncio.Event):
        super().__init__(event)

    def _publish(self, message: SystemMetrics, event_id: str):
        producer_queue.put_nowait(message)