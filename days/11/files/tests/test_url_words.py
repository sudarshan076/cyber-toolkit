import unittest

from cybertoolkit.url_checks import parse
from cybertoolkit.url_checks.words import check


class UrlWordsTest(unittest.TestCase):
    def test_bait_words_are_capped(self):
        points, message = check(parse("https://a.test/login/verify/account/update"))[0]
        self.assertEqual(points, 30)
        self.assertIn("verify", message)

    def test_shortener(self):
        self.assertEqual(check(parse("https://bit.ly/x"))[0][0], 20)

    def test_part_of_a_word_is_ignored(self):
        self.assertEqual(check(parse("https://example.com/accounting")), [])
