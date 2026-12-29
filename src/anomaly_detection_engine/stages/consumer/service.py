import threading
from datetime import datetime
from anomaly_detection_engine.messages.redis.client import translator_config, Redis, RedisConfig, BLOCK_TIMEOUT
from anomaly_detection_engine.schemas.translator_schema import MetricsOverview
from collections import deque

def log(message: str):
    print(datetime.now().strftime("%H:%M:%S.%f"), message)

MAX_SIZE = 10

class Consumer:
    def __init__(
            self,
            consumer_queue: deque,
            shutdown_event: threading.Event, 
            config: RedisConfig=translator_config, 
        ) -> None:
        self.client = Redis.setup(config)
        self.config = config
        self.queue = consumer_queue
        self.shutdown_event = shutdown_event

    def publish(self, payload: str):
        data = MetricsOverview.model_validate_json(payload)
        self.queue.append(data)

    def shutdown(self):
        log("shutdown signal recieved")
        self.shutdown_event.set()

    def recieve(self):
        log("Consumer reading")
        while not self.shutdown_event.is_set():
            messages = self.client.xreadgroup(
                groupname=self.config.group_name,
                consumername=self.config.worker,
                streams={self.config.stream_name: ">"},
                block=BLOCK_TIMEOUT
            )

            if self.shutdown_event.is_set():
                break

            if not messages:
                continue
            try:
                for _, entries in messages:
                    for message_id, fields in entries:
                        self.publish(fields["payload"])

                        self.client.xack(
                            self.config.stream_name,
                            self.config.group_name,
                            message_id
                        )
            except Exception:
                raise
        log("Reciever shutdown")

    
