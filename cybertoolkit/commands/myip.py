import socket
import urllib.request

HELP = "Show this computer's local and public IP"
SERVICE = "https://api.ipify.org"


def local_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        try:
            # No packet is sent: this only makes the system pick a route.
            sock.connect(("192.0.2.1", 80))
            return sock.getsockname()[0]
        except OSError:
            return "127.0.0.1"


def public_ip():
    with urllib.request.urlopen(SERVICE, timeout=10) as response:
        return response.read(64).decode().strip()


def add_arguments(parser):
    parser.add_argument("--local-only", action="store_true", help="skip the web lookup")


def run(args):
    print(f"Local IP:  {local_ip()}")
    if not args.local_only:
        print(f"Public IP: {public_ip()}")
