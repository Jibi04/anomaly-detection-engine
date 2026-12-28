from enum import StrEnum
from dataclasses import dataclass
import math

class ByteUnits(StrEnum):
    Bytes = "B"
    GB = "Gb"
    MB = "Mb"
    KB = "Kb"

@dataclass
class ConvertedBytes:
    size: float
    unit: ByteUnits



GB = 1024**3
MB = 1024**2
KB = 1024

def convert_bytes(size: int | float) -> ConvertedBytes:
    if size >= GB:
        return ConvertedBytes(round(size / GB, 2), ByteUnits.GB)
    if size >= MB:
        return ConvertedBytes(round(size / MB, 2), ByteUnits.MB)
    if size >= KB:
        return ConvertedBytes(round(size / KB, 2), ByteUnits.KB)
    return ConvertedBytes(size, ByteUnits.Bytes)

def get_percentage(value, total) -> float:
    return value * 100 / total