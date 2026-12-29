import redis
from dataclasses import dataclass

@dataclass(frozen=True)
class RedisConfig:
    stream_name: str
    group_name: str
    worker: str 
    host: str = "localhost"
    port: int = 6379
    id: str = "$"
    decode_response: bool = True

STREAM = "metrics:generate"
GROUP = "ingestor_group"
CONSUMER = "theodore_ingestor"
BATCH_SIZE = 10
BLOCK_TIMEOUT = 500 # miliseconds

producer_config = RedisConfig(
    stream_name=STREAM,
    group_name=GROUP,
    worker=CONSUMER
)

translator_config = RedisConfig(
    stream_name="metrics:translate",
    group_name="translator_group",
    worker="theodore_translator"
)

class Redis:

    @staticmethod
    def setup(config: RedisConfig) -> redis.Redis:
        config = config

        client = redis.Redis(
            host=config.host,
            port=config.port,
            decode_responses=config.decode_response
        )

        try:
            client.xgroup_create(
                name=config.stream_name,
                groupname=config.group_name,
                mkstream=True,
                id="$"
            )
        except redis.ResponseError as exc:
            if "BUSYGROUP" not in str(exc):
                raise
        return client


        