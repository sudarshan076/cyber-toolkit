import unittest

from cybertoolkit.url_checks import parse
from cybertoolkit.url_checks.host import check


class UrlHostTest(unittest.TestCase):
    def test_warnings(self):
        for url in ("http://192.0.2.7/", "https://xn--pple-43d.com/", "https://example.com:8081/"):
            with self.subTest(url=url):
                self.assertEqual(len(check(parse(url))), 1)

    def test_normal_host(self):
        self.assertEqual(check(parse("https://example.com:443/")), [])
