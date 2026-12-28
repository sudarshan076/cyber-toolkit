import re

BAIT = {
    "login", "signin", "verify", "verification", "secure", "account", "update",
    "confirm", "password", "wallet", "bonus", "prize", "suspended", "unlock",
}
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd", "cutt.ly", "ow.ly"}


def check(parts):
    findings = []
    words = set(re.split(r"[^a-z]+", f"{parts.hostname} {parts.path} {parts.query}".lower()))
    found = sorted(words & BAIT)
    if found:
        findings.append((min(10 * len(found), 30), "has bait words: " + ", ".join(found)))
    if parts.hostname in SHORTENERS:
        findings.append((20, "uses a link shortener that hides the real address"))
    return findings
