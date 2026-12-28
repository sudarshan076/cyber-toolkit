"""Uses the Have I Been Pwned range API. The password never leaves this computer."""
import getpass
import hashlib

from ..web import fetch

HELP = "Check whether a password appeared in a data breach"
SERVICE = "https://api.pwnedpasswords.com/range/"


def split_hash(password):
    digest = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    return digest[:5], digest[5:]


def find_count(suffix, body):
    for line in body.splitlines():
        candidate, _, count = line.partition(":")
        if candidate.strip() == suffix:
            return int(count)
    return 0


def add_arguments(parser):
    pass


def run(args):
    password = getpass.getpass("Password (hidden): ")
    if not password:
        raise ValueError("no password entered")
    prefix, suffix = split_hash(password)
    page = fetch(SERVICE + prefix)
    if page.status != 200:
        raise ValueError(f"the breach service answered with status {page.status}")
    count = find_count(suffix, page.body)
    if count:
        print(f"Found {count:,} times in breaches. Do not use this password.")
    else:
        print("Not found in known breaches.")
