import asyncio
from fastapi import Depends, APIRouter
from sse_starlette.sse import EventSourceResponse
from anomaly_detection_engine.stages.producer.producer import get_metrics
from anomaly_detection_engine.core.events import get_producer_event

producer = APIRouter(prefix="/producer")

@producer.get("/stream")
async def stream(event: asyncio.Event = Depends(get_producer_event)):
    return EventSourceResponse(
        get_metrics(shutdown_event=event)
        )
