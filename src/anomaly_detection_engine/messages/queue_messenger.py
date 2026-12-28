import asyncio 
from anomaly_detection_engine.sims.producer import ProducerSim

QUEUE = asyncio.LifoQueue(maxsize=10)

class Messenger:
    def __init__(self, queue: asyncio.LifoQueue, shutdown_event: asyncio.Event, producer: ProducerSim):
        self.queue = queue
        self.shutdown_event = shutdown_event
        self.producer = producer

    async def transporter(self, func_callable):
        while not self.shutdown_event.is_set():
            output = await self.queue.get()
            func_callable(output)

    async def run(self, func_callable):
        task1 = asyncio.create_task(
                self.producer.collect()
            )
        task2 = asyncio.create_task(
            self.transporter(func_callable)
        )
    
        await asyncio.gather(task1, task2)
        return "Producer Shtudown!"


