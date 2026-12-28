"""One polite GET request, shared by all website commands."""
import urllib.error
import urllib.request
from collections import namedtuple
from urllib.parse import urlsplit

Page = namedtuple("Page", "url status headers body")
MAX_BYTES = 500_000


def normalise(url):
    url = url if "://" in url else "https://" + url
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise ValueError(f"not a web address: {url}")
    return url


def fetch(url):
    request = urllib.request.Request(normalise(url), headers={"User-Agent": "cybertoolkit"})
    try:
        response = urllib.request.urlopen(request, timeout=10)
    except urllib.error.HTTPError as error:
        response = error  # A 404 page still has useful headers.
    with response:
        body = response.read(MAX_BYTES).decode("utf-8", errors="replace")
        return Page(response.geturl(), response.status, response.headers, body)
