from collections.abc import AsyncGenerator
from sse_starlette.sse import EventSourceResponse

def create_event_stream(
    event_generator: AsyncGenerator
) -> EventSourceResponse:
    return EventSourceResponse(
        event_generator,
        ping=15
    )