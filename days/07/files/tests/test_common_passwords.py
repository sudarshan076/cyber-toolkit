import unittest

from cybertoolkit.commands.strength import rate
from cybertoolkit.common_passwords import is_common


class CommonPasswordTest(unittest.TestCase):
    def test_common(self):
        for password in ("password", "QWERTY", "P@ssw0rd", "P@ssw0rd!"):
            with self.subTest(password=password):
                self.assertTrue(is_common(password))
                self.assertEqual(rate(password), "weak")

    def test_uncommon(self):
        self.assertFalse(is_common("violet-tractor-91-moon"))
