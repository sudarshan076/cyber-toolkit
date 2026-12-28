import unittest

from cybertoolkit.commands.passgen import GROUPS, generate


class PassgenTest(unittest.TestCase):
    def test_length_and_groups(self):
        password = generate(20)
        self.assertEqual(len(password), 20)
        for group in GROUPS:
            self.assertTrue(any(char in group for char in password))

    def test_too_short(self):
        with self.assertRaises(ValueError):
            generate(4)
