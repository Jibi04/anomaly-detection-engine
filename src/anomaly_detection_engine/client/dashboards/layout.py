from rich.console import Group
from anomaly_detection_engine.client.cards.footer_card import footer
from anomaly_detection_engine.client.cards.header_card import header
from anomaly_detection_engine.client.cards.overview_card import overview

layout = {
    "main": lambda state, status: Group(
        header(
            component="SYSTEM MONITOR",
            status=status
        ),
        overview(state),
        footer()
    ),
    "cpu": lambda state, status: Group(
        header(
            component="CPU MONITOR",
            status=status
        ),
        overview(state),
        footer("cpu")
    ),
    "memory": lambda state, status: Group(
        header(
            component="MEMORY MONITOR",
            status=status
        ),
        overview(state),
        footer("memory")
    ),
    "disk": lambda state, status: Group(
        header(
            component="DISK MONITOR",
            status=status
        ),
        overview(state),
        footer("disk")
    ),
    "network": lambda state, status: Group(
        header(
            component="NETWORK MONITOR",
            status=status
        ),
        overview(state),
        footer("network")
    )
}
