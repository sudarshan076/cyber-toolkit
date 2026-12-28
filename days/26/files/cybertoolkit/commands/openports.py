"""Limited to private addresses. Only check machines you own or may test."""
import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor

HELP = "Check common ports on this computer or your LAN"
PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 80: "HTTP", 139: "NetBIOS", 443: "HTTPS",
    445: "SMB", 3000: "dev server", 3306: "MySQL", 3389: "Remote Desktop",
    5432: "PostgreSQL", 5900: "VNC", 6379: "Redis", 8000: "dev server",
    8080: "HTTP alternative", 27017: "MongoDB",
}


def check_target(text):
    ip = ipaddress.ip_address("127.0.0.1" if text == "localhost" else text)
    if ip.is_global or not (ip.is_private or ip.is_loopback):
        raise ValueError("only private and loopback addresses are allowed")
    return str(ip)


def is_open(ip, port, timeout=0.5):
    try:
        with socket.create_connection((ip, port), timeout=timeout):
            return True
    except OSError:
        return False


def add_arguments(parser):
    parser.add_argument("ip", nargs="?", default="127.0.0.1")


def run(args):
    ip = check_target(args.ip)
    with ThreadPoolExecutor(max_workers=16) as pool:
        results = list(pool.map(lambda port: is_open(ip, port), PORTS))
    found = [port for port, result in zip(PORTS, results) if result]
    for port in found:
        print(f"open  {port:<6} {PORTS[port]}")
    print(f"{len(found)} of {len(PORTS)} common ports open on {ip}")
