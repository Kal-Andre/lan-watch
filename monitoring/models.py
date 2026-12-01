from dataclasses import dataclass
from datetime import datetime
from enum import Enum

# I'm adopting enum so that i defined a fixed collection of valid outcomes rather than just plain boolean
# and arbitrary strings
class ProbeStatus(str, Enum):
    SUCCESS = "success"
    TIMEOUT = "timeout"
    UNREACHABLE = "unreachable"
    DNS_ERROR = "dns_error"
    EXECUTION_ERROR = "execution_error"
    UNKNOWN_ERROR = "unknown_error"

@dataclass
class Target:
    id: str
    name: str
    host: str
    # timeout_seconds:float = 2.0

@dataclass
class ProbeResult:
    target_id: str
    checked_at: datetime
    status: ProbeStatus
    latency_ms: float | None = None
    error: str | None = None