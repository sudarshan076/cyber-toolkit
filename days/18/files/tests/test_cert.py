import ssl
import unittest

from cybertoolkit.commands.cert import days_left

EXPIRY = "Jan 11 00:00:00 2030 GMT"


class CertTest(unittest.TestCase):
    def test_days_left(self):
        start = ssl.cert_time_to_seconds("Jan  1 00:00:00 2030 GMT")
        self.assertEqual(days_left(EXPIRY, start), 10)

    def test_expired_is_negative(self):
        later = ssl.cert_time_to_seconds("Jan 21 00:00:00 2030 GMT")
        self.assertEqual(days_left(EXPIRY, later), -10)
