import asyncio
from anomaly_detection_engine.messages.queue_messenger import Messenger
from anomaly_detection_engine.stages.sims.producer import ProducerSim
from anomaly_detection_engine.stages.sims import producer_queue

async def consumer(queue: asyncio.LifoQueue, shutdown_event: asyncio.Event):
    while not shutdown_event.is_set():
        output = await queue.get()
        print(output)

async def runner(producer: ProducerSim, event: asyncio.Event):
    task1 = asyncio.create_task(
        producer.collect()
    )
    task2 = asyncio.create_task(
        consumer(producer_queue, shutdown_event=event)
    )

    await asyncio.gather(task1, task2)
    return "shutdown complete"

shutdown_event = asyncio.Event()
producer = ProducerSim(shutdown_event)

messenger = Messenger(
    queue=producer_queue,
    shutdown_event=shutdown_event,
    producer=producer
)


if __name__ == "__main__":
    try:
        asyncio.run(runner(producer, shutdown_event))
    except KeyboardInterrupt:
        print("Shutdown Initiated!!")


