import unittest

from cybertoolkit.commands.pwned import find_count, split_hash


class PwnedTest(unittest.TestCase):
    def test_split_hash(self):
        prefix, suffix = split_hash("password")
        self.assertEqual(prefix, "5BAA6")
        self.assertEqual(len(suffix), 35)

    def test_find_count(self):
        self.assertEqual(find_count("ABC", "XYZ:4\r\nABC:12\r\n"), 12)
        self.assertEqual(find_count("NOPE", "ABC:12"), 0)
