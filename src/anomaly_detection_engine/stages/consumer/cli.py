import threading
import typer
import queue
import time
from collections import deque
from anomaly_detection_engine.stages.consumer.service import Consumer, MAX_SIZE
from anomaly_detection_engine.stages.consumer.ui.main import go_live


dashboard_app = typer.Typer()

@dashboard_app.command("run-dash")
def run_dashboard():
    print("dashboard initialized")
    shutdown_event = threading.Event()
    consumer_queue = deque(maxlen=MAX_SIZE)
    consumer = Consumer(shutdown_event=shutdown_event, consumer_queue=consumer_queue)
    t1 = threading.Thread(target=consumer.recieve, name="consumer:reciever")
    t1.start()
    go_live(consumer_queue=consumer_queue)
    consumer.shutdown()
    print("shutdown requested")


if __name__ == "__main__":
    # response = asyncio.run(
    #     messenger.run(func_callable=runner)
    # )
    # print(response)
    dashboard_app()