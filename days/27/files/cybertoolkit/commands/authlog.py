import re
from collections import Counter

HELP = "Find repeated failed SSH logins in a log file"
FAILED = re.compile(r"Failed password for (?:invalid user )?(.*) from (\S+) port \d+")


def count_failures(lines):
    matches = (FAILED.search(line) for line in lines)
    return Counter(match.group(2) for match in matches if match)


def add_arguments(parser):
    parser.add_argument("file")
    parser.add_argument("--threshold", type=int, default=5)


def run(args):
    with open(args.file, encoding="utf-8", errors="replace") as file:
        failures = count_failures(file)
    for ip, count in failures.most_common():
        label = "ATTACK?" if count >= args.threshold else ""
        print(f"{count:>6}  {ip:40} {label}".rstrip())
    print(f"{sum(failures.values())} failed logins from {len(failures)} addresses")
