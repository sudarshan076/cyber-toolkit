import os
import shlex

HELP = "Choose a tool from a menu"


def split_options(text):
    """Keep backslashes in Windows paths."""
    if os.name != "nt":
        return shlex.split(text)
    return [part.strip('"') for part in shlex.split(text, posix=False)]


def add_arguments(parser):
    pass


def run(args):
    from ..cli import load_commands, main

    commands = {name: module for name, module in load_commands().items() if name != "menu"}
    names = list(commands)
    while True:
        print()
        for number, name in enumerate(names, 1):
            print(f"{number:>2}. {name:14} {commands[name].HELP}")
        choice = input("Number, or q to quit: ").strip().lower()
        if choice in ("q", ""):
            return 0
        if not choice.isdigit() or not 1 <= int(choice) <= len(names):
            print("Please choose a number from the list.")
            continue
        name = names[int(choice) - 1]
        options = input(f"Options for {name} (for example a link or file, or leave empty): ")
        try:
            main([name] + split_options(options))
        except SystemExit:
            pass  # argparse already explained the problem.
        except ValueError as error:
            print(f"error: {error}")
