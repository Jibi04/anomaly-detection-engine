import time
from rich.console import Console
from readchar import key, readkey
from anomaly_detection_engine.schemas.translator_schema import MetricsOverview
from anomaly_detection_engine.stages.consumer.service import consumer_queue
from anomaly_detection_engine.stages.consumer.ui.dashboards.layout import METRIC_MAP
from anomaly_detection_engine.schemas.dashboard_schema import ConnectionStatus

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
