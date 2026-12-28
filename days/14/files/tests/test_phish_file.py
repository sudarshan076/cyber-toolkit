import unittest

from cybertoolkit.commands.phish_file import find_links


class PhishFileTest(unittest.TestCase):
    def test_find_links(self):
        text = "See https://a.test/x. Or (http://b.test) and again https://a.test/x"
        self.assertEqual(find_links(text), ["https://a.test/x", "http://b.test"])
