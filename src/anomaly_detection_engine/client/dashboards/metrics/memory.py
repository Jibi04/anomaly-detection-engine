from rich.panel import Panel
from rich.text import Text
from rich.console import Console, Group
from rich.table import Table
from rich.box import SIMPLE

from anomaly_detection_engine.schemas.producer_schema import VirtualMemory, MemoryMetrics, SwapMemory, MemoryRates
from anomaly_detection_engine.schemas.translator_schema import MetricReport, MetricType
from anomaly_detection_engine.client.cards.summary_card import summary_card
from anomaly_detection_engine.infrastructure.types import RenderableType
# from anomaly_detection_engine.sims.translator import dashboard
from anomaly_detection_engine.infrastructure.unit_conveter import convert_bytes, get_percentage
from anomaly_detection_engine.client.dashboards.styles import rule, get_style_from_status
from anomaly_detection_engine.client.cards.anomaly_card import anomaly_analysis

def memory_overview(snapshot: MetricReport) -> Panel:
    metadata: MemoryMetrics = snapshot.metric_info.metadata
    swap = metadata.swap
    virtual = metadata.virtual

    stotal = convert_bytes(swap.total)
    vtotal = convert_bytes(virtual.total)

    s_utilization = Text(f"swap utilization: {swap.percent}%")
    v_utilization = Text(f"physical utilization: {virtual.percent}%")
    s_total = Text(f"swap total: {stotal.size} {stotal.unit}")
    v_total = Text(f"virtual total: {vtotal.size} {vtotal.size}")

    renderable = Group(
        s_utilization,
        v_utilization
    )

    return summary_card(metric_type=MetricType.MEMORY, renderable=renderable)

def memory_utilization(snapshot: MetricReport, section: str = "Memory Utilization") -> Panel:
    table = Table.grid(expand=True)
    header = rule(section)
    metadata: MemoryMetrics = snapshot.metric_info.metadata
    swap = metadata.swap
    virtual = metadata.virtual

    style = get_style_from_status(snapshot.status)
    table.add_column()
    table.add_column()
    table.add_column()
    table.add_column()

    table.add_row(snapshot.title, "", "", Text(snapshot.status.capitalize()), style=style)
    table.add_row(
        "\nphysical total",
        "\nphysical utilization",
        "\nswap total",
        "\nswap utilization",
    )

    swap_total = convert_bytes(swap.total)
    virtual_total = convert_bytes(virtual.total)

    table.add_row(
        Text(f"{virtual_total.size} {virtual_total.unit}"),
        Text(f"{virtual.percent}%"),
        Text(f"{swap_total.size} {swap_total.unit}"),
        Text(f"{swap.percent}%")
    )

    renderable = Group(
        header,
        table
    )

    return Panel(renderable, box=SIMPLE)

def memory_breakdown(snapshot: MetricReport, title: str = "Physical Memory", section: str="Memory Breakdown") -> Panel:
    style = get_style_from_status(snapshot.status)
    metadata: MemoryMetrics = snapshot.metric_info.metadata
    rates: MemoryRates = snapshot.metric_info.context.rates.memory

    header = rule(section)
    swap = metadata.swap
    virtual = metadata.virtual

    virtual_renderable = virtual_memory_breakdown(snapshot=virtual, style=style)
    swap_renderable = swap_memory_breakdown(snapshot=swap, rates=rates, style=style)

    table = Table.grid(
        expand=True
        )
    table.add_column()
    table.add_column()
    table.add_row(
        virtual_renderable,
        swap_renderable
    )
    renderable = Group(
        header,
        # "\n",
        table
    )
    return Panel(renderable, box=SIMPLE)
    
    
def virtual_memory_breakdown(*, snapshot: VirtualMemory, style):
    section_title = Text("Physical Memory", style=style)
    
    used = convert_bytes(snapshot.used)
    available = convert_bytes(snapshot.available)
    cached = convert_bytes(snapshot.cached or 0)
    total = convert_bytes(snapshot.total)

    table = Table.grid(expand=True)
    table.add_column()
    table.add_column()
    table.add_row("", "")
    table.add_row(
        "Total:",
        f"{total.size} {total.unit}"
    )
    table.add_row(
        "Used:",
        f"{used.size} {used.unit}"
    )
    table.add_row(
            "Available:",
            f"{available.size} {available.unit}"
        )
    table.add_row(
            "Cached:",
            f"{cached.size} {cached.unit}"
        )

    return Group(section_title, table)

def swap_memory_breakdown(*, snapshot: SwapMemory, rates: MemoryRates,  style) -> RenderableType:
    section_title = Text("Swap Memory", style=style)

    total = convert_bytes(snapshot.total)
    used = convert_bytes(snapshot.used)
    free = convert_bytes(snapshot.free)
    swap_in = convert_bytes(rates.swap_in_rate)
    swap_out = convert_bytes(rates.swap_out_rate)

    table = Table.grid(expand=True)
    table.add_column()
    table.add_column()
    table.add_row("", "")
    table.add_row(
        "Total:",
        f"{total.size} {total.unit}"
    )
    table.add_row(
        "Used:",
        f"{used.size} {used.unit}"
    )
    table.add_row(
            "Free:",
            f"{free.size} {free.unit}"
        )
    table.add_row(
            "Swap In:",
            f"{swap_in.size} {swap_in.unit}/s"
        )
    table.add_row(
            "Swap Out:",
            f"{swap_out.size} {swap_out.unit}/s"
        )

    return Group(section_title, table)

def memory_main(report: MetricReport):
    return Group(
        memory_utilization(report),
        memory_breakdown(report),
        anomaly_analysis(report)
    )

if __name__ == "__main__":
    console = Console()
    # console.print(memory_overview(dashboard.memory))
    # console.print(memory_utilization(dashboard.memory))
    # console.print(memory_breakdown(dashboard.memory))
    # console.print(memory_main(dashboard.memory))

