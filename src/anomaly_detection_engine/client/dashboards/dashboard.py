import time
from rich.console import Console
from readchar import readchar, key

from anomaly_detection_engine.schemas.translator_schema import MetricType
from anomaly_detection_engine.schemas.producer_schema import SystemMetrics, MetricsSnapshot
from anomaly_detection_engine.schemas.dashboard_schema import ConnectionStatus
from anomaly_detection_engine.client.dashboards.layout import EVENT_MAP, layout
from anomaly_detection_engine.sims.translator import dashboard


console = Console()
class Consumer:
    def collect(self):
        status = ConnectionStatus.LIVE
        data: MetricsSnapshot | None = self.__get_metrics()
        if data is None:
            status = ConnectionStatus.OFFLINE

        return data, status

    def __get_metrics(self) -> MetricsSnapshot:...
    def __get_active_metric(self) -> MetricType:...

    def live_sim(self):
        previous_char: str = ""
        chars = list(layout.keys())
        max_index = len(chars) - 1
        stale_data = None
        while True:
            data, status = self.collect()
            char = readchar()
            match char:
                case "q":
                    break
                case key.UP:
                    current_index = chars.index(previous_char)
                    new_index = current_index + 1
                    if not new_index > max_index:
                        current_index = new_index
                    char = chars[current_index]
                case key.DOWN:
                    current_index = chars.index(previous_char)
                    new_index -= 1
                    if not new_index < 0:
                        current_index = new_index
                    char = chars[current_index]
                case _:
                    if char not in layout:
                        char = previous_char
            if data is None:
                data = stale_data
            renderable = layout[char](data, status)
            console.print(renderable)

            previous_char = char
            stale_data = data
            time.sleep(.2)



    # def live_orchestrator(self):


        


# def main(*, overview: MetricsSnapshot, connection_status: ConnectionStatus, active_metric: MetricType):
#     metric_report = EVENT_MAP[active_metric](overview.metrics)
    
#     return layout[active_metric](metric_report, connection_status)

if __name__ == "__main__":
    console.print(main(dashboard, ConnectionStatus.LIVE, active_metric=MetricType.MEMORY))
