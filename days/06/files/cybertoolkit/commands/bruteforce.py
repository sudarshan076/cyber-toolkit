"""Teaching demo: it only attacks a password typed into this program."""
import getpass
import hashlib
import itertools
import string
import time

HELP = "Simulate brute force on a short password you type"
ALPHABET = string.ascii_lowercase + string.digits
MAX_LENGTH = 5


def crack(target_hash, max_length=MAX_LENGTH):
    """Return (password, attempts), or (None, attempts) when nothing matches."""
    attempts = 0
    for length in range(1, max_length + 1):
        for letters in itertools.product(ALPHABET, repeat=length):
            attempts += 1
            guess = "".join(letters)
            if hashlib.sha256(guess.encode()).hexdigest() == target_hash:
                return guess, attempts
    return None, attempts


def add_arguments(parser):
    pass


def run(args):
    password = getpass.getpass(f"Test password, 1-{MAX_LENGTH} of a-z and 0-9 (hidden): ")
    if not 1 <= len(password) <= MAX_LENGTH or any(c not in ALPHABET for c in password):
        raise ValueError(f"use 1 to {MAX_LENGTH} lowercase letters or digits")
    start = time.perf_counter()
    found, attempts = crack(hashlib.sha256(password.encode()).hexdigest())
    elapsed = time.perf_counter() - start
    print(f"Found '{found}' after {attempts:,} guesses in {elapsed:.2f} seconds")
