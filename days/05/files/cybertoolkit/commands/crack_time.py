import getpass

from .strength import entropy_bits

HELP = "Estimate how long a password would take to guess"

# Rough guesses per second, only meant to show the difference in scale.
SCENARIOS = {
    "Online login with rate limits": 10,
    "Stolen slow hash (bcrypt)": 1e5,
    "Stolen fast hash (MD5)": 1e11,
}
UNITS = (("years", 31557600), ("days", 86400), ("hours", 3600), ("minutes", 60))


def seconds_to_crack(bits, guesses_per_second):
    """On average half of all combinations are tried."""
    return 2 ** (bits - 1) / guesses_per_second


def human_time(seconds):
    if seconds < 1:
        return "under a second"
    for name, size in UNITS:
        if seconds >= size:
            value = seconds / size
            return "over a million years" if name == "years" and value > 1e6 else f"{value:,.0f} {name}"
    return f"{seconds:.0f} seconds"


def add_arguments(parser):
    pass


def run(args):
    bits = entropy_bits(getpass.getpass("Password (hidden): "))
    for name, speed in SCENARIOS.items():
        print(f"{name:32} {human_time(seconds_to_crack(bits, speed))}")
    print("These are best cases. Common words and patterns fall much faster.")
