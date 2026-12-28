import ipaddress


def is_ip(host):
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False


def check(parts):
    findings = []
    host = parts.hostname
    if is_ip(host):
        findings.append((35, "uses a raw IP address instead of a name"))
    if "xn--" in host or not host.isascii():
        findings.append((30, "uses special letters that can imitate another site"))
    if parts.port not in (None, 80, 443):
        findings.append((10, f"uses unusual port {parts.port}"))
    return findings
