# For windows implementation.
def build_command(host: str, timeout_ms: int) -> list[str]:
    return ["ping", "-n", "1", "-w", str(timeout_ms), host]