import ipaddress
import unittest

from cybertoolkit.commands.myip import local_ip


class MyIpTest(unittest.TestCase):
    def test_local_ip_is_an_address(self):
        ipaddress.ip_address(local_ip())
