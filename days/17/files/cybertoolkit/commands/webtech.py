import re

from ..web import fetch

HELP = "Guess what a website is built with"
BODY_PATTERNS = {
    "WordPress": r"/wp-(content|includes)/",
    "Shopify": r"cdn\.shopify\.com",
    "Next.js": r"/_next/static/",
    "Nuxt": r"/_nuxt/",
    "Wix": r"static\.wixstatic\.com",
    "Drupal": r"/sites/default/files/|Drupal\.settings",
    "jQuery": r"jquery[.\-\w]*\.js",
    "Bootstrap": r"bootstrap[.\-\w]*\.(css|js)",
}
COOKIE_PATTERNS = {"PHP": "PHPSESSID", "Laravel": "laravel_session", "Java": "JSESSIONID"}


def detect(headers, body):
    found = set()
    lowered = {name.lower(): value for name, value in headers.items()}
    for name in ("server", "x-powered-by"):
        if lowered.get(name):
            found.add(lowered[name])
    if "cf-ray" in lowered:
        found.add("Cloudflare")
    for tech, pattern in BODY_PATTERNS.items():
        if re.search(pattern, body, re.IGNORECASE):
            found.add(tech)
    cookies = " ".join(v for k, v in headers.items() if k.lower() == "set-cookie")
    found.update(tech for tech, cookie in COOKIE_PATTERNS.items() if cookie in cookies)
    return sorted(found, key=str.lower)


def add_arguments(parser):
    parser.add_argument("url")


def run(args):
    page = fetch(args.url)
    print(page.url)
    for tech in detect(page.headers, page.body) or ["nothing recognised"]:
        print(f"  - {tech}")
