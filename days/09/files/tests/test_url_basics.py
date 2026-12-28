import unittest

from cybertoolkit.url_checks import inspect, parse


def messages(url):
    return " ".join(message for _, message in inspect(url))


class UrlBasicsTest(unittest.TestCase):
    def test_clean_link(self):
        self.assertEqual(inspect("https://example.com/about"), [])

    def test_http_and_at_sign(self):
        text = messages("http://example.com@evil.test/")
        self.assertIn("HTTPS", text)
        self.assertIn("@", text)

    def test_rejects_other_schemes(self):
        with self.assertRaises(ValueError):
            parse("file:///etc/passwd")
