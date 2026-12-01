# For windows implementation.
import re
def build_command(host: str, timeout_ms: int) -> list[str]:
    return ["ping", "-n", "1", "-w", str(timeout_ms), host]

# Catch latency time
def parse_latency(output: str) -> float | None:
    match = re.search(r"time[=<]\s*(\d+)\s*ms", output, re.IGNORECASE)

    if match:
        return float(match.group(1))
    return None