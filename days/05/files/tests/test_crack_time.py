import unittest

from cybertoolkit.commands.crack_time import human_time, seconds_to_crack


class CrackTimeTest(unittest.TestCase):
    def test_seconds(self):
        self.assertEqual(seconds_to_crack(11, 1024), 1)

    def test_human_time(self):
        self.assertEqual(human_time(0.1), "under a second")
        self.assertEqual(human_time(120), "2 minutes")
        self.assertEqual(human_time(86400 * 3), "3 days")
        self.assertEqual(human_time(1e30), "over a million years")
