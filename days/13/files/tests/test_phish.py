import unittest

from cybertoolkit.commands.phish import score, verdict
from cybertoolkit.url_checks import inspect


class PhishTest(unittest.TestCase):
    def test_bad_link(self):
        self.assertEqual(verdict(score(inspect("http://paypa1.com/login"))), "HIGH RISK")

    def test_good_link(self):
        self.assertEqual(verdict(score(inspect("https://github.com/explore"))), "LOW RISK")

    def test_score_is_capped(self):
        self.assertEqual(score([(80, "a"), (80, "b")]), 100)
