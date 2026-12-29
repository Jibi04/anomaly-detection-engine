from rich.console import Group
from anomaly_detection_engine.stages.consumer.ui.cards.header_card import header
from anomaly_detection_engine.stages.consumer.ui.cards.footer_card import footer
from anomaly_detection_engine.stages.consumer.ui.dashboards.metrics.cpu import cpu_main
from anomaly_detection_engine.stages.consumer.ui.dashboards.metrics.memory import memory_main
from anomaly_detection_engine.schemas.translator_schema import MetricType

layout = {
    # "overview": lambda metric_report, connection_status: Group(
    #     header(
    #         active_layer="SYSTEM MONITOR",
    #         connection_status=connection_status
    #     ),
    #     overview(metric_report),
    #     footer()
    # ),
    "cpu": lambda metric_report, connection_status: Group(
        header(
            active_layer="CPU MONITOR",
            connection_status=connection_status
        ),
        cpu_main(metric_report),
        footer("cpu")
    ),
    "memory": lambda metric_report, connection_status: Group(
        header(
            active_layer="MEMORY MONITOR",
            connection_status=connection_status
        ),
        memory_main(metric_report),
        footer("memory")
    ),
    # "disk": lambda metric_report, connection_status: Group(
    #     header(
    #         active_layer="DISK MONITOR",
    #         connection_status=connection_status
    #     ),
    #     disk(metric_report),
    #     footer("disk")
    # ),
    # "network": lambda metric_report, connection_status: Group(
    #     header(
    #         active_layer="NETWORK MONITOR",
    #         connection_status=connection_status
    #     ),
    #     network(metric_report),
    #     footer("network")
    # )
}

EVENT_MAP = {
    "cpu": lambda event: event.cpu,
    "network": lambda event: event.network,
    "disk": lambda event: event.disk,
    "memory": lambda event: event.memory
}

METRIC_MAP = {
    "0": MetricType.OVERVIEW,
    "1": MetricType.CPU,
    "2": MetricType.MEMORY,
    "3": MetricType.DISK,
    "4": MetricType.NETWORK,
}
if __name__ == "__main__":
    print(list(layout.keys()))
