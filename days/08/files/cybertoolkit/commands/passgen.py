import secrets
import string

HELP = "Generate random passwords"
GROUPS = (string.ascii_lowercase, string.ascii_uppercase, string.digits, "!@#$%&*-_=+?")


def generate(length=16):
    if length < 12:
        raise ValueError("use a length of at least 12")
    everything = "".join(GROUPS)
    while True:
        password = "".join(secrets.choice(everything) for _ in range(length))
        # Retrying keeps every valid password equally likely.
        if all(any(char in group for char in password) for group in GROUPS):
            return password


def add_arguments(parser):
    parser.add_argument("--length", type=int, default=16)
    parser.add_argument("--count", type=int, default=1)


def run(args):
    for _ in range(args.count):
        print(generate(args.length))
