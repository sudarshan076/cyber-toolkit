"""Reads the ARP table the system already keeps. It sends no scan traffic."""
import re
import subprocess
from pathlib import Path

HELP = "List devices this computer has seen on its network"
ENTRY = re.compile(
    r"(\d{1,3}(?:\.\d{1,3}){3})\b.*?\b((?:[0-9a-f]{1,2}[:-]){5}[0-9a-f]{1,2})\b", re.IGNORECASE
)


def parse_arp(text):
    devices = {}
    for line in text.splitlines():
        match = ENTRY.search(line)
        if not match:
            continue
        ip, mac = match.groups()
        mac = ":".join(part.zfill(2) for part in re.split("[:-]", mac.lower()))
        if mac in ("ff:ff:ff:ff:ff:ff", "00:00:00:00:00:00") or mac.startswith("01:00:5e"):
            continue  # Broadcast, incomplete and multicast entries are not devices.
        devices[ip] = mac
    return devices


def neighbours():
    table = Path("/proc/net/arp")
    if table.exists():
        return parse_arp(table.read_text())
    return parse_arp(subprocess.run(["arp", "-a"], capture_output=True, text=True).stdout)


def add_arguments(parser):
    pass


def run(args):
    devices = neighbours()
    for ip, mac in devices.items():
        print(f"{ip:16} {mac}")
    print(f"{len(devices)} devices seen recently")
