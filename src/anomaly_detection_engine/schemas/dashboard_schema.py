from enum import StrEnum

class ConnectionStatus(StrEnum):
    OFFLINE = "offline"
    CONNECTING = "connecting"
    LIVE = "live"
