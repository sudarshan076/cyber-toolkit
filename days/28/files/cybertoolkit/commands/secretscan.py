import re
from pathlib import Path

from .baseline import SKIP

HELP = "Find passwords and keys left in code"
MAX_BYTES = 1_000_000
PATTERNS = {
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b"),
    "Private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "Hard-coded secret": re.compile(
        r"(?i)\b\w*(?:password|passwd|secret|api_?key|token)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]"
    ),
}


def scan_text(text):
    """Return (line number, kind). The secret itself is never shown."""
    return [
        (number, kind)
        for number, line in enumerate(text.splitlines(), 1)
        for kind, pattern in PATTERNS.items()
        if pattern.search(line)
    ]


def add_arguments(parser):
    parser.add_argument("folder")


def run(args):
    root = Path(args.folder)
    if not root.is_dir():
        raise ValueError(f"not a folder: {root}")
    total = 0
    for path in sorted(root.rglob("*")):
        if SKIP & set(path.relative_to(root).parts) or path.is_symlink() or not path.is_file():
            continue
        if path.stat().st_size > MAX_BYTES:
            continue
        for number, kind in scan_text(path.read_text(encoding="utf-8", errors="ignore")):
            print(f"{path}:{number}  {kind}")
            total += 1
    print(f"{total} possible secrets found")
    return 1 if total else 0
