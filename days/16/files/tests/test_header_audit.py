import unittest

from cybertoolkit.commands.header_audit import EXPECTED, missing_headers


class HeaderAuditTest(unittest.TestCase):
    def test_all_missing(self):
        self.assertEqual(missing_headers({}), list(EXPECTED))

    def test_case_does_not_matter(self):
        self.assertNotIn("Referrer-Policy", missing_headers({"referrer-policy": "no-referrer"}))

    def test_frame_ancestors_replaces_x_frame_options(self):
        headers = {"Content-Security-Policy": "frame-ancestors 'none'"}
        self.assertNotIn("X-Frame-Options", missing_headers(headers))
