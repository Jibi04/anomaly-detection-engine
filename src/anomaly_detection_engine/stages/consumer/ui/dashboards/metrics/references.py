metadata = {
    "cpu": {
        "engine": "workload",
        "supporting": ["load", "frequency", "processes"],
        "title": "per-core utilization"
    },
    "memory": {
            "engine": "capacity",
            "supporting": ["available memory", "cache", "swap"],
            "title": "memory composition"
        },
    "network": {
            "engine": "traffic",
            "supporting": ["packets", "errors", "interfaces"],
            "title": "RX/TX throughput"
        },
    "disk": {
            "engine": "storage + I/O",
            "supporting": ["partitions", "operators", "I/O time"],
            "title": "capacity and throughput"
        }
}