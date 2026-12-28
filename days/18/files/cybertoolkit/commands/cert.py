import socket
import ssl
import time

HELP = "Check a website's TLS certificate"


def days_left(not_after, now=None):
    now = time.time() if now is None else now
    return int((ssl.cert_time_to_seconds(not_after) - now) // 86400)


def get_certificate(host, port=443):
    """Also fails when the certificate is invalid, because it is verified."""
    context = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=10) as raw:
        with context.wrap_socket(raw, server_hostname=host) as secure:
            return secure.getpeercert(), secure.version()


def add_arguments(parser):
    parser.add_argument("host", help="for example example.com")
    parser.add_argument("--port", type=int, default=443)


def run(args):
    cert, version = get_certificate(args.host, args.port)
    issuer = dict(pair for group in cert["issuer"] for pair in group)
    left = days_left(cert["notAfter"])
    print(f"Host:     {args.host}")
    print(f"Issuer:   {issuer.get('organizationName', 'unknown')}")
    print(f"Protocol: {version}")
    print(f"Expires:  {cert['notAfter']} ({left} days left)")
    if left < 14:
        print("Warning: renew this certificate soon")
