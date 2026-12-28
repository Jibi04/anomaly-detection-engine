from rich.console import Group
from anomaly_detection_engine.client.cards.footer_card import footer
from anomaly_detection_engine.client.cards.header_card import header
from anomaly_detection_engine.client.dashboards.metrics.cpu import cpu_main
from anomaly_detection_engine.client.dashboards.metrics.memory import memory_main


layout = {
    # "main": lambda metric_snapshot, connection_status: Group(
    #     header(
    #         active_layer="SYSTEM MONITOR",
    #         connection_status=connection_status
    #     ),
    #     overview(metric_snapshot),
    #     footer()
    # ),
    "1": lambda metric_snapshot, connection_status: Group(
        header(
            active_layer="CPU MONITOR",
            connection_status=connection_status
        ),
        cpu_main(metric_snapshot),
        footer("cpu")
    ),
    "2": lambda metric_snapshot, connection_status: Group(
        header(
            active_layer="MEMORY MONITOR",
            connection_status=connection_status
        ),
        memory_main(metric_snapshot),
        footer("memory")
    ),
    # "3": lambda metric_snapshot, connection_status: Group(
    #     header(
    #         active_layer="DISK MONITOR",
    #         connection_status=connection_status
    #     ),
    #     disk(metric_snapshot),
    #     footer("disk")
    # ),
    # "4": lambda metric_snapshot, connection_status: Group(
    #     header(
    #         active_layer="NETWORK MONITOR",
    #         connection_status=connection_status
    #     ),
    #     network(metric_snapshot),
    #     footer("network")
    # )
}


EVENT_MAP = {
    "cpu": lambda event: event.cpu,
    "network": lambda event: event.network,
    "disk": lambda event: event.disk,
    "memory": lambda event: event.memory
}

if __name__ == "__main__":
    print(list(layout.keys()))
