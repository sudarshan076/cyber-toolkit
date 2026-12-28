import unittest

from cybertoolkit.commands.webreport import build_report, certificate_line
from cybertoolkit.web import Page


class WebReportTest(unittest.TestCase):
    def test_report(self):
        page = Page("https://a.test", 200, {"Server": "nginx"}, "")
        report = build_report(page, "Valid.")
        self.assertIn("# Website report: https://a.test", report)
        self.assertIn("- nginx", report)
        self.assertIn("Content-Security-Policy", report)

    def test_http_site(self):
        self.assertIn("does not use HTTPS", certificate_line("http://a.test"))
