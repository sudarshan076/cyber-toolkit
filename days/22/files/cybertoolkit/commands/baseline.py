import json
from pathlib import Path

from .hashfile import hash_file

HELP = "Record the hashes of all files in a folder"
SKIP = {".git", "__pycache__", ".venv", "node_modules"}


def snapshot(folder, ignore=None):
    folder = Path(folder)
    if not folder.is_dir():
        raise ValueError(f"not a folder: {folder}")
    ignored = Path(ignore).resolve() if ignore else None
    hashes = {}
    for path in sorted(folder.rglob("*")):
        relative = path.relative_to(folder)
        if SKIP & set(relative.parts) or path.is_symlink() or not path.is_file():
            continue
        if path.resolve() != ignored:
            hashes[relative.as_posix()] = hash_file(path)
    return hashes


def add_arguments(parser):
    parser.add_argument("folder")
    parser.add_argument("--output", default="baseline.json")


def run(args):
    hashes = snapshot(args.folder, ignore=args.output)
    Path(args.output).write_text(json.dumps(hashes, indent=2), encoding="utf-8")
    print(f"Saved {len(hashes)} file hashes to {args.output}")
