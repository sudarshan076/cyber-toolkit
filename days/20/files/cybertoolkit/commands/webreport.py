from pathlib import Path
from urllib.parse import urlsplit

from ..web import fetch
from .cert import days_left, get_certificate
from .header_audit import EXPECTED, missing_headers
from .webtech import detect

HELP = "Write a Markdown security report for a website"


def certificate_line(url):
    parts = urlsplit(url)
    if parts.scheme != "https":
        return "The site does not use HTTPS."
    cert, version = get_certificate(parts.hostname, parts.port or 443)
    return f"Valid, {days_left(cert['notAfter'])} days left, {version}."


def build_report(page, certificate):
    lines = [f"# Website report: {page.url}", "", "## Certificate", "", certificate, ""]
    lines += ["## Missing security headers", ""]
    lines += [f"- **{n}**: {EXPECTED[n]}" for n in missing_headers(page.headers)] or ["None."]
    lines += ["", "## Technologies seen", ""]
    lines += [f"- {tech}" for tech in detect(page.headers, page.body)] or ["None recognised."]
    return "\n".join(lines) + "\n"


def add_arguments(parser):
    parser.add_argument("url")
    parser.add_argument("--output", default="web-report.md")


def run(args):
    page = fetch(args.url)
    report = build_report(page, certificate_line(page.url))
    Path(args.output).write_text(report, encoding="utf-8")
    print(f"Saved {args.output}")
