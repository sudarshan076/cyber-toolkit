"""Reads the text of a link. It never opens the link."""
from ..url_checks import inspect

HELP = "Check a link for signs of phishing"


def add_arguments(parser):
    parser.add_argument("url", nargs="+")


def run(args):
    for url in args.url:
        print(url)
        for _, message in inspect(url) or [(0, "no warning signs found")]:
            print(f"  - {message}")
