"""Command line entry point. Every module in cybertoolkit/commands is a command."""
import argparse
import importlib
import pkgutil
import sys

from . import commands


def load_commands():
    found = {}
    for info in pkgutil.iter_modules(commands.__path__):
        module = importlib.import_module(f"{commands.__name__}.{info.name}")
        found[info.name.replace("_", "-")] = module
    return dict(sorted(found.items()))


def build_parser():
    parser = argparse.ArgumentParser(
        prog="cybertoolkit", description="Small defensive security tools."
    )
    subparsers = parser.add_subparsers(dest="command", metavar="command")
    for name, module in load_commands().items():
        sub = subparsers.add_parser(name, help=module.HELP, description=module.HELP)
        module.add_arguments(sub)
        sub.set_defaults(run=module.run)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not hasattr(args, "run"):
        parser.print_help()
        return 0
    try:
        return args.run(args) or 0
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130
