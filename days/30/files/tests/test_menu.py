import unittest
from unittest.mock import patch

from cybertoolkit.cli import main


class MenuTest(unittest.TestCase):
    def test_bad_choice_then_quit(self):
        with patch("builtins.input", side_effect=["999", "q"]):
            self.assertEqual(main(["menu"]), 0)

    def test_missing_option_does_not_crash(self):
        with patch("builtins.input", side_effect=["1", "", "q"]):
            self.assertEqual(main(["menu"]), 0)
