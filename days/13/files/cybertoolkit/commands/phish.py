"""Reads the text of a link. It never opens the link."""
from ..url_checks import inspect

HELP = "Check a link for signs of phishing"


def score(findings):
    return min(sum(points for points, _ in findings), 100)


def verdict(points):
    if points >= 60:
        return "HIGH RISK"
    if points >= 30:
        return "SUSPICIOUS"
    return "LOW RISK"


def add_arguments(parser):
    parser.add_argument("url", nargs="+")


def run(args):
    for url in args.url:
        findings = inspect(url)
        points = score(findings)
        print(f"{verdict(points)} ({points}/100)  {url}")
        for value, message in sorted(findings, reverse=True):
            print(f"  +{value:<3} {message}")
    print("A low score does not prove that a link is safe.")
