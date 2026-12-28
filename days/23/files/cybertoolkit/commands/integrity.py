import json
from pathlib import Path

from .baseline import snapshot

HELP = "Show files changed since the baseline"


def compare(old, new):
    return {
        "added": sorted(new.keys() - old.keys()),
        "removed": sorted(old.keys() - new.keys()),
        "changed": sorted(name for name in old.keys() & new.keys() if old[name] != new[name]),
    }


def add_arguments(parser):
    parser.add_argument("folder")
    parser.add_argument("--baseline", default="baseline.json")


def run(args):
    old = json.loads(Path(args.baseline).read_text(encoding="utf-8"))
    result = compare(old, snapshot(args.folder, ignore=args.baseline))
    for kind, names in result.items():
        for name in names:
            print(f"{kind:8} {name}")
    total = sum(len(names) for names in result.values())
    print(f"{total} differences")
    return 1 if total else 0
