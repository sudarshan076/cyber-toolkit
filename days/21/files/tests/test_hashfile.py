import tempfile
import unittest
from pathlib import Path

from cybertoolkit.cli import main
from cybertoolkit.commands.hashfile import hash_file

ABC = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


class HashFileTest(unittest.TestCase):
    def test_hash_and_verify(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "abc.txt")
            path.write_bytes(b"abc")
            self.assertEqual(hash_file(path), ABC)
            self.assertEqual(main(["hashfile", str(path), "--expect", ABC.upper()]), 0)
            self.assertEqual(main(["hashfile", str(path), "--expect", "00"]), 1)
