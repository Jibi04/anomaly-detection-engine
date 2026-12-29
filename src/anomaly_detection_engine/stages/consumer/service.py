from anomaly_detection_engine.messages.redis.client import translator_config, Redis, RedisConfig, BLOCK_TIMEOUT
from queue import LifoQueue

consumer_queue = LifoQueue(maxsize=10)
class Consumer:
    def __init__(self, config: RedisConfig=translator_config, consumer_queue: LifoQueue = consumer_queue) -> None:
        self.client = Redis.setup(config)
        self.config = config
        self.queue = consumer_queue

    def recieve(self):
        while True:
            messages = self.client.xreadgroup(
                groupname=self.config.group_name,
                consumername=self.config.worker,
                streams={self.config.stream_name: ">"},
                block=BLOCK_TIMEOUT
            )

            if not messages:
                continue
            try:
                for _, entries in messages:
                    for message_id, fields in entries:
                        self.queue.put(fields["payload"])

                        self.client.xack(
                            self.config.stream_name,
                            self.config.group_name,
                            message_id
                        )
            except Exception:
                raise

    
