import ipaddress

HELP = "Say whether an IP is public, private or reserved"


def classify(text):
    ip = ipaddress.ip_address(text)
    if ip.is_loopback:
        return "loopback"
    if ip.is_link_local:
        return "link-local"
    if ip.is_multicast:
        return "multicast"
    if ip.is_unspecified:
        return "unspecified"
    if ip.is_global:
        return "public"
    if ip.is_private:
        return "private"
    return "reserved"


def add_arguments(parser):
    parser.add_argument("ip", nargs="+")


def run(args):
    for text in args.ip:
        ip = ipaddress.ip_address(text)
        print(f"{text}: IPv{ip.version}, {classify(text)}")
