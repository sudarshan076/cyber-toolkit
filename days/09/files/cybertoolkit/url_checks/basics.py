def check(parts):
    findings = []
    if parts.scheme == "http":
        findings.append((15, "does not use HTTPS"))
    if "@" in parts.netloc:
        findings.append((40, "has @ before the real host name"))
    if parts.hostname.count(".") >= 4:
        findings.append((15, "has many subdomains"))
    return findings
