# Cyber Toolkit

Small defensive security tools in Python. Standard library only, so there is nothing to install.

```
python -m cybertoolkit --help
```

| Command | What it does | Example |
|---|---|---|
| `version` | Show the toolkit version | `version` |
| `ipinfo` | Say whether an IP is public, private or reserved | `ipinfo 192.168.1.10` |
| `myip` | Show this computer's local and public IP | `myip` |
| `strength` | Estimate how strong a password is | `strength` |
| `crack-time` | Estimate how long a password would take to guess | `crack-time` |
| `bruteforce` | Simulate brute force on a short password you type | `bruteforce` |
| `passgen` | Generate random passwords | `passgen --length 20` |
| `phish` | Check a link for signs of phishing | `phish "http://paypa1.com/login"` |
| `phish-file` | Check every link in a text file | `phish-file message.txt` |
| `headers` | Show the response headers of a website | `headers example.com` |
| `header-audit` | Find missing security headers on a website | `header-audit example.com` |
| `webtech` | Guess what a website is built with | `webtech example.com` |
| `cert` | Check a website's TLS certificate | `cert example.com` |
| `sitefiles` | Read a site's robots.txt and security.txt | `sitefiles example.com` |
| `webreport` | Write a Markdown security report for a website | `webreport example.com` |
| `hashfile` | Hash a file or verify its checksum | `hashfile README.md` |
| `baseline` | Record the hashes of all files in a folder | `baseline .` |
| `integrity` | Show files changed since the baseline | `integrity .` |
| `neighbours` | List devices this computer has seen on its network | `neighbours` |
| `new-devices` | Show devices not seen on earlier runs | `new-devices` |
| `openports` | Check common ports on this computer or your LAN | `openports 127.0.0.1` |
| `authlog` | Find repeated failed SSH logins in a log file | `authlog auth.log` |
| `secretscan` | Find passwords and keys left in code | `secretscan .` |
| `pwned` | Check whether a password appeared in a data breach | `pwned` |
| `menu` | Choose a tool from a menu | `menu` |

Put `python -m cybertoolkit` before each example.

## Tests

```
python -m unittest discover
```

## Responsible use

For learning and defence. Only test systems you own or have permission to test.
