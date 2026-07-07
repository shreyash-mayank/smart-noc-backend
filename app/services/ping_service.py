import platform
import subprocess


def ping_host(ip):
    """
    Ping a host once and return its status.
    """

    param = "-n" if platform.system().lower() == "windows" else "-c"

    command = ["ping", param, "1", ip]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        return {
            "ip": ip,
            "status": "UP"
        }

    return {
        "ip": ip,
        "status": "DOWN"
    }