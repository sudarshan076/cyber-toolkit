from urllib.parse import urljoin

from ..web import fetch, normalise

HELP = "Read a site's robots.txt and security.txt"


def field_values(text, field):
    values = []
    for line in text.splitlines():
        name, separator, value = line.partition(":")
        value = value.split("#")[0].strip()
        if separator and name.strip().lower() == field.lower() and value:
            values.append(value)
    return values


def read_text(base, path):
    """Return the file, or '' when it is missing or is really an HTML page."""
    page = fetch(urljoin(normalise(base), path))
    is_html = "html" in page.headers.get("Content-Type", "").lower()
    return "" if page.status != 200 or is_html else page.body


def add_arguments(parser):
    parser.add_argument("url")


def run(args):
    disallowed = field_values(read_text(args.url, "/robots.txt"), "Disallow")
    contacts = field_values(read_text(args.url, "/.well-known/security.txt"), "Contact")
    print(f"robots.txt: {len(disallowed)} disallowed paths")
    for path in disallowed[:15]:
        print(f"  {path}")
    print("security.txt contact: " + (", ".join(contacts) or "none published"))
