import json
from pathlib import Path

from .neighbours import neighbours

HELP = "Show devices not seen on earlier runs"


def find_new(devices, known):
    return {ip: mac for ip, mac in devices.items() if mac not in known}


def add_arguments(parser):
    parser.add_argument("--known", default="known_devices.json")


def run(args):
    path = Path(args.known)
    known = set(json.loads(path.read_text(encoding="utf-8"))) if path.exists() else set()
    devices = neighbours()
    new = find_new(devices, known)
    for ip, mac in new.items():
        print(f"NEW  {ip:16} {mac}")
    path.write_text(json.dumps(sorted(known | set(devices.values())), indent=2), encoding="utf-8")
    print(f"{len(new)} new, {len(devices)} seen now")
