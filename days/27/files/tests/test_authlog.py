import unittest

from cybertoolkit.commands.authlog import count_failures

LOG = """Jan 1 10:00:00 host sshd[1]: Failed password for root from 192.0.2.5 port 22 ssh2
Jan 1 10:00:01 host sshd[1]: Failed password for invalid user bob from 192.0.2.5 port 23 ssh2
Jan 1 10:00:02 host sshd[1]: Accepted password for amy from 192.0.2.9 port 24 ssh2
""".splitlines()


class AuthLogTest(unittest.TestCase):
    def test_count(self):
        self.assertEqual(count_failures(LOG), {"192.0.2.5": 2})
