import time
import queue
import random
import threading
from rich.live import Live
from rich.console import Console
from readchar import key, readkey
from collections import deque
from anomaly_detection_engine.schemas.dashboard_schema import ConnectionStatus
from anomaly_detection_engine.schemas.translator_schema import MetricsOverview, MetricReport
from anomaly_detection_engine.stages.consumer.ui.dashboards.layout import METRIC_MAP, layout, EVENT_MAP

def go_live(consumer_queue: deque):
    connection_status: ConnectionStatus = ConnectionStatus.LIVE
    console = Console()
    stale_data: MetricsOverview | None = None
    console.print("Live Running.")

    with Live(transient=True, auto_refresh=False, console=console) as live:
        while True:
            try:
                try:
                    data: MetricsOverview = consumer_queue.pop()
                    connection_status = ConnectionStatus.LIVE
                except IndexError:
                    connection_status = ConnectionStatus.OFFLINE
                    data = stale_data

                char = "1"

                match char:
                    case "q":
                        live.stop()
                        end_live = True
                        break
                    # case key.UP:
                    #     print("up key pressed")
                    # case key.DOWN:
                    #     print("down key pressed")
                    case _:
                        if char not in METRIC_MAP:
                            metric = METRIC_MAP["0"]
                        else:
                            metric = METRIC_MAP[char]
                if data is None:
                    continue
                metric_report: MetricReport = EVENT_MAP[metric](data)
                renderable = layout[metric](metric_report, connection_status)

                live.update(renderable)
                live.refresh()
                stale_data = data
                time.sleep(1)
            except KeyboardInterrupt:
                break
    print("Live ended")

def main() -> None:
    connection_status: ConnectionStatus = ConnectionStatus.LIVE
    console = Console()

    while True:
        print("dash running")
        # data: MetricsOverview = consumer_queue.get(block=False)
        char = readkey()
        print(char)
        match char:
            case "q":
                break
            case key.UP:
                print("up key pressed")
            case key.DOWN:
                print("down key pressed")
            case _:
                if char not in METRIC_MAP:
                    continue
                metric = METRIC_MAP[char]
                print(f"{metric}, starting")
                # metric_report: MetricReport = EVENT_MAP[metric](data)
                # renderable = layout[metric](metric_report, connection_status)
        time.sleep(.2)
        # console.print(renderable)
