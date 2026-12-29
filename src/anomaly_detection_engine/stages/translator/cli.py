import asyncio

from async_typer import AsyncTyper
from anomaly_detection_engine.stages.translator.service import Translator
from anomaly_detection_engine.messages.redis.client import producer_config, Redis

translator_app = AsyncTyper()

@translator_app.command("translate")
async def translate():
    shutdown_event = asyncio.Event()
    translator = Translator(
        shutdown_event=shutdown_event,
        client=Redis.setup(producer_config)
    )

    try:
        await translator.recieve()
    except KeyboardInterrupt:
        translator.shutdown()

if __name__ == "__main__":
    translator_app()