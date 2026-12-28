import unittest

from cybertoolkit.cli import load_commands, main


class CliTest(unittest.TestCase):
    def test_every_command_has_the_required_parts(self):
        for name, module in load_commands().items():
            with self.subTest(command=name):
                self.assertTrue(module.HELP)
                self.assertTrue(callable(module.add_arguments))
                self.assertTrue(callable(module.run))

    def test_version_runs(self):
        self.assertEqual(main(["version"]), 0)
