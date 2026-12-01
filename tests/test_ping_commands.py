import subprocess
from monitoring.platforms import linux_ping, windows_ping

host = "124.162.1.1" # test ip
timeout_ms = 2000

linux_command = linux_ping.build_command(host, timeout_ms)
'''windows_command = windows_ping.build_command(host, timeout_ms)

print("Linux command: ")
print(linux_command)

print("\nWindows command:")
print(windows_command)'''

try:
    result = subprocess.run(linux_command, capture_output=True, text=True, timeout=4)

    print("Return code: ", result.returncode)
    print("Standard output:")
    print(result.stdout)
    print("Standard error:")
    print(result.stderr)

except subprocess.TimeoutExpired:
    print("The ping process exceeded its safety timeout.")