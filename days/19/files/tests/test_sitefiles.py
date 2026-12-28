import unittest

from cybertoolkit.commands.sitefiles import field_values

ROBOTS = """User-agent: *
Disallow: /admin  # private
disallow: /tmp
Disallow:
"""


class SiteFilesTest(unittest.TestCase):
    def test_disallow(self):
        self.assertEqual(field_values(ROBOTS, "Disallow"), ["/admin", "/tmp"])

    def test_contact_keeps_colons(self):
        text = "Contact: mailto:security@example.com"
        self.assertEqual(field_values(text, "contact"), ["mailto:security@example.com"])
