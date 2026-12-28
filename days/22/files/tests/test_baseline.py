import tempfile
import unittest
from pathlib import Path

from cybertoolkit.commands.baseline import snapshot


class BaselineTest(unittest.TestCase):
    def test_snapshot(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "sub").mkdir()
            (root / ".git").mkdir()
            (root / "sub" / "a.txt").write_text("a")
            (root / ".git" / "config").write_text("x")
            (root / "out.json").write_text("{}")
            self.assertEqual(list(snapshot(root, root / "out.json")), ["sub/a.txt"])

    def test_missing_folder(self):
        with self.assertRaises(ValueError):
            snapshot("no-such-folder")
