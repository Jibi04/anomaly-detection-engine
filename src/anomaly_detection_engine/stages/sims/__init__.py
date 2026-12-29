import asyncio
from multiprocessing.managers import BaseManager
from multiprocessing import Process


class CustomManager(BaseManager):...
CustomManager.register("LifoQueue", asyncio.LifoQueue)


producer_queue = asyncio.LifoQueue(maxsize=10)
translator_queue = asyncio.LifoQueue(maxsize=10)