from ..web import fetch

HELP = "Find missing security headers on a website"
EXPECTED = {
    "Strict-Transport-Security": "keeps visitors on HTTPS",
    "Content-Security-Policy": "limits which scripts can run",
    "X-Content-Type-Options": "stops file type guessing",
    "X-Frame-Options": "stops other sites framing the page",
    "Referrer-Policy": "limits what other sites learn about visits",
}


def missing_headers(headers):
    present = {name.lower() for name in headers.keys()}
    missing = [name for name in EXPECTED if name.lower() not in present]
    policy = next((v for k, v in headers.items() if k.lower() == "content-security-policy"), "")
    if "frame-ancestors" in policy and "X-Frame-Options" in missing:
        missing.remove("X-Frame-Options")  # The newer rule does the same job.
    return missing


def add_arguments(parser):
    parser.add_argument("url")


def run(args):
    page = fetch(args.url)
    missing = missing_headers(page.headers)
    print(f"{page.url}: {len(EXPECTED) - len(missing)} of {len(EXPECTED)} covered")
    for name in missing:
        print(f"  missing {name}: {EXPECTED[name]}")
