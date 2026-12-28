import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from cybertoolkit.web import fetch, normalise


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(404 if self.path == "/missing" else 200)
        self.send_header("X-Test", "yes")
        self.end_headers()
        self.wfile.write(b"hello")

    def log_message(self, *args):
        pass


class WebTest(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def test_fetch(self):
        page = fetch(self.base)
        self.assertEqual((page.status, page.body, page.headers["x-test"]), (200, "hello", "yes"))

    def test_error_page_is_returned(self):
        self.assertEqual(fetch(self.base + "/missing").status, 404)

    def test_normalise(self):
        self.assertEqual(normalise("example.com"), "https://example.com")
        with self.assertRaises(ValueError):
            normalise("file:///etc/passwd")
