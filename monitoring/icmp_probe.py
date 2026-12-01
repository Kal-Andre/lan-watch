# WHAT icmp_probe.py DOES.
# 1. Detect the operating system — determine whether LAN Watch is running on Linux or Windows.

# 2. Select the correct implementation — import the corresponding platform module.

# 3. Build the ping command — request the command using the target host and configured timeout.

# 4. Execute the command — run ping using Python's subprocess module.

# 5. Interpret the outcome — determine the appropriate ProbeStatus and extract latency when available.

from datetime import datetime, timezone
import subprocess  # to run the commands
from monitoring.probe import ProbeEngine
from monitoring.models import Target, ProbeResult, ProbeStatus
# Detecting of the OS
import platform
from monitoring.platforms import linux_ping, windows_ping

class ICMPProbe(ProbeEngine):
    # The constructor will hold our timeout configuration, while probe() will implement the actual probing process.
    def __init__(self, timeout_ms: int = 2000):
        self.timeout_ms = timeout_ms


    # OS detection
    def _get_platform_module(self): # the underscore indicates that this is an internal helper method, intended for use by the class itself.
        system = platform.system()

        if system == "Linux":
            return linux_ping
        elif system == "Windows":
            return windows_ping
        else:
            return None  # We deliberately return None for unsupported systems. Later, probe() will translate that into ProbeStatus.EXECUTION_ERROR.

        
    def probe(self, target: Target) -> ProbeResult:
         checked_at = datetime.now(timezone.utc)
    
         platform_module = self._get_platform_module()
    
         if platform_module is None:
             return ProbeResult(
                 target_id=target.id,
                 checked_at=checked_at,
                 status=ProbeStatus.EXECUTION_ERROR,
                 error="Unsupported operating system"
             )
    
         command = platform_module.build_command(
             target.host,
             self.timeout_ms
         )
    
         try:
             result = subprocess.run(
                 command,
                 capture_output=True,
                 text=True,
                 timeout=(self.timeout_ms / 1000) + 2
             )
    
         except subprocess.TimeoutExpired:
             return ProbeResult(
                 target_id=target.id,
                 checked_at=checked_at,
                 status=ProbeStatus.EXECUTION_ERROR,
                 error="Ping process exceeded its safety timeout"
             )
    
         except (FileNotFoundError, OSError) as exc:
             return ProbeResult(
                 target_id=target.id,
                 checked_at=checked_at,
                 status=ProbeStatus.EXECUTION_ERROR,
                 error=str(exc)
             )
    
         status, latency, error = self._classify_result(
             result,
             platform_module
         )
    
         return ProbeResult(
             target_id=target.id,
             checked_at=checked_at,
             status=status,
             latency_ms=latency,
             error=error
         )
    
     # Recognizing succcessful probes
    def _classify_result(self, result, platform_module):
        if result.returncode == 0:
            latency = platform_module.parse_latency(result.stdout)

            return ProbeStatus.SUCCESS, latency, None

        output = result.stdout + result.stderr

        if "unknown host" in output.lower() or "name or service not known" in output.lower():
            return ProbeStatus.DNS_ERROR, None, output.strip()

        if "destination host unreachable" in output.lower() or "destination net unreachable" in output.lower():
            return ProbeStatus.UNREACHABLE, None, output.strip()

        if "100% packet loss" in output.lower() or "request timed out" in output.lower():
            return ProbeStatus.TIMEOUT, None, output.strip()

        if result.returncode < 0:
            return ProbeStatus.EXECUTION_ERROR, None, output.strip()

        return ProbeStatus.UNKNOWN_ERROR, None, output.strip() or "Unclassified ping failure"