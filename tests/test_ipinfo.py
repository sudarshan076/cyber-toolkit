import unittest

from cybertoolkit.commands.ipinfo import classify


class IpInfoTest(unittest.TestCase):
    def test_classify(self):
        cases = {
            "8.8.8.8": "public",
            "192.168.1.10": "private",
            "127.0.0.1": "loopback",
            "169.254.1.1": "link-local",
            "224.0.0.1": "multicast",
            "::1": "loopback",
        }
        for ip, expected in cases.items():
            with self.subTest(ip=ip):
                self.assertEqual(classify(ip), expected)

    def test_rejects_bad_input(self):
        with self.assertRaises(ValueError):
            classify("999.1.1.1")
