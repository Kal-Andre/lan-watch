# For linux OS

def build_command(host: str, timeout_ms: int) -> list[str]:
    timeout_seconds = max(1, (timeout_ms + 999) // 1000)
    # Rounding upward.
    return ["ping", "-c", "1", "-W", str(timeout_seconds), host]