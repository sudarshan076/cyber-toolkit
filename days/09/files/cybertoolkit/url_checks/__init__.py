"""Phishing checks. Each module defines check(parts) -> list of (points, message)."""
import importlib
import pkgutil
from urllib.parse import urlsplit


def parse(url):
    url = url.strip()
    parts = urlsplit(url if "://" in url else "http://" + url)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise ValueError(f"not a web link: {url}")
    return parts


def inspect(url):
    parts = parse(url)
    findings = []
    for info in pkgutil.iter_modules(__path__):
        findings += importlib.import_module(f"{__name__}.{info.name}").check(parts)
    return findings
