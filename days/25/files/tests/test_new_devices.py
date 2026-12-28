import unittest

from cybertoolkit.commands.new_devices import find_new


class NewDevicesTest(unittest.TestCase):
    def test_find_new(self):
        devices = {"10.0.0.2": "aa", "10.0.0.3": "bb"}
        self.assertEqual(find_new(devices, {"aa"}), {"10.0.0.3": "bb"})
