from dataclasses import dataclass
from datetime import datetime

@dataclass
class Target:
    id: str
    name: str
    host: str
    timeout_seconds:float = 2.0

@dataclass
class ProbeResult:
    target_id: str
    checkedUp: datetime
    success: bool
    latency_ms: float | None = None
    error_message: str | None = None