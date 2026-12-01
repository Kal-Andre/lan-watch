# For linux OS
import re

def build_command(host: str, timeout_ms: int) -> list[str]:
    timeout_seconds = max(1, (timeout_ms + 999) // 1000)
    # Rounding upward.
    return ["ping", "-c", "1", "-W", str(timeout_seconds), host]

#Catch latency time
def parse_latency(output: str) -> float | None:
    match = re.search(r"time[=<]([\d.]+)\s*ms", output)

    if match:
        return float(match.group(1))

    return None