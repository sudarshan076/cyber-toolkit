import unittest

from cybertoolkit.commands.strength import entropy_bits, pool_size, rate


class StrengthTest(unittest.TestCase):
    def test_pool_size(self):
        self.assertEqual(pool_size("abc"), 26)
        self.assertEqual(pool_size("aB1"), 62)

    def test_longer_is_stronger(self):
        self.assertGreater(entropy_bits("abcdefgh"), entropy_bits("abcd"))

    def test_rating(self):
        self.assertEqual(rate(""), "weak")
        self.assertEqual(rate("abc"), "weak")
        self.assertEqual(rate("tR7!mQz2#Lp9&xWc"), "strong")
