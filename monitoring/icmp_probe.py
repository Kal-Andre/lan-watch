# WHAT icmp_probe.py DOES.
# 1. Detect the operating system — determine whether LAN Watch is running on Linux or Windows.

# 2. Select the correct implementation — import the corresponding platform module.

# 3. Build the ping command — request the command using the target host and configured timeout.

# 4. Execute the command — run ping using Python's subprocess module.

# 5. Interpret the outcome — determine the appropriate ProbeStatus and extract latency when available.

from monitoring.probe import ProbeEngine
from monitoring.models import Target, ProbeResult
# Detecting of the OS
import platform
from monitoring.platforms import linux_ping, windows_ping

class ICMPProbe(ProbeEngine):
    # The constructor will hold our timeout configuration, while probe() will implement the actual probing process.
    def __init__(self, timeout_ms: int = 2000):
        self.timeout_ms = timeout_ms

    def probe(self, target: Target) -> ProbeResult:
        platform_module = self._get_platform_module()

        if platform_module is None:
            raise RuntimeError("Unsupported operating system")

        command = platform_module.build_command(target.host, self.timeout_ms)

    # OS detection
    def _get_platform_module(self): # the underscore indicates that this is an internal helper method, intended for use by the class itself.
        system = platform.system()

        if system == "Linux":
            return linux_ping
        elif system == "Windows":
            return windows_ping
        else:
            return None  # We deliberately return None for unsupported systems. Later, probe() will translate that into ProbeStatus.EXECUTION_ERROR.