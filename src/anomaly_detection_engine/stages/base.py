import asyncio
from fastapi import FastAPI
from contextlib import asynccontextmanager
from anomaly_detection_engine.stages.producer.router import producer


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.producer_event = asyncio.Event()
    app.state.producer_event.clear()

    yield

    app.state.producer_event.set()

app = FastAPI(lifespan=lifespan)
app.include_router(router=producer)