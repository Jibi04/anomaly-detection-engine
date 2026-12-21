from fastapi import Request

def get_producer_event(request: Request):
    return request.app.state.producer_event