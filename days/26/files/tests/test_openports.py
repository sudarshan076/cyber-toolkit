import socket
import unittest

from cybertoolkit.commands.openports import check_target, is_open


class OpenPortsTest(unittest.TestCase):
    def test_target_rules(self):
        self.assertEqual(check_target("localhost"), "127.0.0.1")
        self.assertEqual(check_target("192.168.1.5"), "192.168.1.5")
        with self.assertRaises(ValueError):
            check_target("8.8.8.8")

    def test_open_port(self):
        with socket.create_server(("127.0.0.1", 0)) as server:
            self.assertTrue(is_open("127.0.0.1", server.getsockname()[1]))
