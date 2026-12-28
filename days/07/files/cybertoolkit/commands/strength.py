import getpass
import math
import string

from ..common_passwords import is_common

HELP = "Estimate how strong a password is"


def pool_size(password):
    pools = (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation)
    size = sum(len(pool) for pool in pools if any(char in pool for char in password))
    if any(all(char not in pool for pool in pools) for char in password):
        size += 100
    return size


def entropy_bits(password):
    """Upper bound: assumes every character was picked at random."""
    if not password:
        return 0.0
    return len(password) * math.log2(pool_size(password))


def rate(password):
    if is_common(password):
        return "weak"
    bits = entropy_bits(password)
    if bits < 40:
        return "weak"
    if bits < 60:
        return "fair"
    if bits < 80:
        return "good"
    return "strong"


def add_arguments(parser):
    pass


def run(args):
    password = getpass.getpass("Password (hidden): ")
    print(f"Rating: {rate(password)} ({entropy_bits(password):.0f} bits at most)")
    if is_common(password):
        print("This is a very common password. Attackers try these first.")
