import unittest

from cybertoolkit.commands.webtech import detect


class WebTechTest(unittest.TestCase):
    def test_detect(self):
        headers = {"Server": "nginx", "Set-Cookie": "PHPSESSID=1", "CF-RAY": "abc"}
        body = '<link href="/wp-content/a.css"><script src="/js/jquery-3.7.min.js">'
        self.assertEqual(
            detect(headers, body), ["Cloudflare", "jQuery", "nginx", "PHP", "WordPress"]
        )

    def test_nothing(self):
        self.assertEqual(detect({}, "<p>hi</p>"), [])
