from .. import __version__

HELP = "Show the toolkit version"


def add_arguments(parser):
    pass


def run(args):
    print(f"cybertoolkit {__version__}")
