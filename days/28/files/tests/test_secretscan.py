import unittest

from cybertoolkit.commands.secretscan import scan_text


class SecretScanTest(unittest.TestCase):
    # Fake values are joined here so that scanners do not flag this file.
    def test_finds_secrets(self):
        samples = {
            "AWS access key": "AKIA" + "A" * 16,
            "GitHub token": "ghp" + "_" + "a" * 36,
            "Private key": "-----BEGIN RSA " + "PRIVATE KEY-----",
            "Hard-coded secret": "db_password" + " = '" + "x" * 10 + "'",
        }
        for kind, text in samples.items():
            with self.subTest(kind=kind):
                self.assertEqual(scan_text("\n" + text), [(2, kind)])

    def test_ignores_normal_code(self):
        self.assertEqual(scan_text("password = input()"), [])
