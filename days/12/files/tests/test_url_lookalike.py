import unittest

from cybertoolkit.url_checks import parse
from cybertoolkit.url_checks.lookalike import check, edit_distance, main_name


class LookalikeTest(unittest.TestCase):
    def test_edit_distance(self):
        self.assertEqual(edit_distance("google", "gogle"), 1)
        self.assertEqual(edit_distance("cat", "cat"), 0)

    def test_main_name(self):
        self.assertEqual(main_name("www.google.com.np"), "google")
        self.assertEqual(main_name("mail.google.com"), "google")

    def test_fakes(self):
        for host in ("paypa1.com", "gooogle.com", "paypal-help.test", "apple.evil.test"):
            with self.subTest(host=host):
                self.assertEqual(len(check(parse("https://" + host))), 1)

    def test_real_sites(self):
        for host in ("paypal.com", "www.google.com.np", "pineapple.com"):
            with self.subTest(host=host):
                self.assertEqual(check(parse("https://" + host)), [])
