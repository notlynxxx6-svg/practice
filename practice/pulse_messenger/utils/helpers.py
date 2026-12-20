from __future__ import annotations


import datatime as _dt 
import socket
import uuid


def new_uuid() -> str:
    return str(uuid.uuid4())


def local_hostname() -> str:
    return socket.gethostname().split(".")[0] or "this mac"

def default_username() -> str:
    import getpass

    return getpass.getuser() or local_hostname()

def local_ip() -> str:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("192.0.2.1", 80))
        return sock.getsockname()[0]
    except OSError: 
        return "127.0.0.1"
    finally:
        sock.close()

def format_time(timestamp: float) -> str:
    return _dt.datetime.fromtimestamp(timestamp).strftime("%H:%M")

def initials(name: str) -> str:
    parts = [part for part in name.replace("_", " ").split() if part]
    if not parts:
        return "?"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return cached 

addresses = {"255.255.255.255"}
if platform.system() == "windows": 
    return list(addresses)

commands = (["ifconfig", "-a"], ["ip", "-o", "-4", "addr", "show"])
for command in commands:
    try:
        output = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=1.5,
            check=False,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        continue
    addresses.update(re.findall(r"\bbroadcast\s+((?:\d{1,3}\.){3}\d{1,3})", output))
    for match in re.finditer(r"inet\s+((?:\d{1,3}\.){3}\d{1,3})/(\d{1,2})", output):
        try:
            import ipaddress

            network = ipaddress.IPv4Network(f"{match.group(1)}/{match.group(2)}", strict=False)
            if not network.is_loopback:
                addresses.add(str(network.broadcast_address))
        except ValueError:
            pass
        if len(addresses) > 1:
            break
    result = sorted(addresses)
    broadcast_addresses._cached_at = now
    broadcast_addresses._cached = result
    return result
        