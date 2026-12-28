from ..web import fetch

HELP = "Show the response headers of a website"


def add_arguments(parser):
    parser.add_argument("url")


def run(args):
    page = fetch(args.url)
    print(f"{page.status}  {page.url}")
    for name, value in page.headers.items():
        print(f"{name}: {value}")
