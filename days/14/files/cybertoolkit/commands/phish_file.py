import re
from pathlib import Path

from ..url_checks import inspect
from .phish import score, verdict

HELP = "Check every link in a text file"
LINK = re.compile(r"https?://[^\s<>\"']+", re.IGNORECASE)


def find_links(text):
    links = (link.rstrip(".,;:!?)]") for link in LINK.findall(text))
    return list(dict.fromkeys(links))


def add_arguments(parser):
    parser.add_argument("file")


def run(args):
    links = find_links(Path(args.file).read_text(encoding="utf-8", errors="replace"))
    results = []
    for link in links:
        try:
            results.append((score(inspect(link)), link))
        except ValueError:
            results.append((100, link))
    for points, link in sorted(results, reverse=True):
        print(f"{verdict(points):10} {points:>3}  {link}")
    print(f"{len(links)} links checked")
