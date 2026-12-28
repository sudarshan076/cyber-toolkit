import unittest

from cybertoolkit.commands.neighbours import parse_arp


class NeighboursTest(unittest.TestCase):
    def test_linux(self):
        text = "192.168.1.1  0x1  0x2  AA:bb:cc:dd:ee:01  *  wlan0"
        self.assertEqual(parse_arp(text), {"192.168.1.1": "aa:bb:cc:dd:ee:01"})

    def test_windows(self):
        text = "  192.168.1.1   aa-bb-cc-dd-ee-01   dynamic\n  192.168.1.255  ff-ff-ff-ff-ff-ff  static"
        self.assertEqual(parse_arp(text), {"192.168.1.1": "aa:bb:cc:dd:ee:01"})

    def test_mac(self):
        text = "? (192.168.1.1) at a:b:cc:dd:ee:1 on en0 ifscope [ethernet]"
        self.assertEqual(parse_arp(text), {"192.168.1.1": "0a:0b:cc:dd:ee:01"})
