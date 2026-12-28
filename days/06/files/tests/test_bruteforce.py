import hashlib
import unittest

from cybertoolkit.commands.bruteforce import crack


class BruteForceTest(unittest.TestCase):
    def test_finds_password(self):
        found, attempts = crack(hashlib.sha256(b"b2").hexdigest(), 2)
        self.assertEqual(found, "b2")
        self.assertGreater(attempts, 36)

    def test_gives_up(self):
        self.assertEqual(crack("not-a-hash", 1), (None, 36))
