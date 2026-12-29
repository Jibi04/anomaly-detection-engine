import typer
import asyncio
from async_typer import AsyncTyper
from contextlib import suppress

from anomaly_detection_engine.stages.producer.service import Producer

producer_app = AsyncTyper()

@producer_app.command("produce")
async def produce_metrics(
    run_background: bool = typer.Option(False, "--d")
):
    shutdown_event = asyncio.Event()
    producer = Producer(event=shutdown_event)
    task: asyncio.Task | None = None

    try:
        if run_background:
            task = asyncio.create_task(
                producer.collect()
            )
        else:
            await producer.collect()
    except KeyboardInterrupt:
        print("shudown signal recieved")
        shutdown_event.set()
        if task:
            task.cancel()
            with suppress(asyncio.CancelledError):
                await task

if __name__ == "__main__":
    producer_app()
