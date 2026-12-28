import unittest

from cybertoolkit.commands.integrity import compare


class IntegrityTest(unittest.TestCase):
    def test_compare(self):
        result = compare({"a": "1", "b": "1", "c": "1"}, {"a": "1", "b": "2", "d": "1"})
        self.assertEqual(result, {"added": ["d"], "removed": ["c"], "changed": ["b"]})
