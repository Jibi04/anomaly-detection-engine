import asyncio
from fastapi import Depends, APIRouter
from fastapi.responses import JSONResponse
from anomaly_detection_engine.api.routes.base import create_event_stream
from anomaly_detection_engine.stages.producer.service import Producer
from anomaly_detection_engine.api.dependencies import get_producer_event

producer = APIRouter(prefix="/producer")

@producer.get("/stream")
async def stream(event: asyncio.Event = Depends(get_producer_event)):
    producer = Producer(event)
    return create_event_stream(
        producer.collect()
    )

@producer.get("/stop")
def stop(event: asyncio.Event = Depends(get_producer_event)):
    event.set()
    return JSONResponse({"status": 'stopped'})
