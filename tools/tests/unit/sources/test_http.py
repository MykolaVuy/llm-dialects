"""Uses a real server on localhost."""
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from app.errors import SourceError
from app.sources.http import HttpFetcher, NotFound


class HttpFetcherTest(unittest.TestCase):
    def setUp(self):
        self.statuses, self.hits, test = [], 0, self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                test.hits += 1
                self.send_response(test.statuses.pop(0))
                self.end_headers()
                self.wfile.write(b"data")

            def log_message(self, *args):
                pass

        server = HTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.url = "http://127.0.0.1:%d/" % server.server_port
        self.fetcher = HttpFetcher(timeout=5, retries=3, sleep=lambda seconds: None)

    def test_retries_temporary_failures(self):
        self.statuses = [503, 200]
        self.assertEqual(self.fetcher.fetch(self.url), b"data")

    def test_gives_up(self):
        self.statuses = [503] * 3
        with self.assertRaisesRegex(SourceError, "HTTP 503"):
            self.fetcher.fetch(self.url)
        self.assertEqual(self.hits, 3)

    def test_definite_answers_are_not_retried(self):
        for status, expected in ((404, NotFound), (403, SourceError)):
            self.statuses, self.hits = [status], 0
            with self.subTest(status), self.assertRaises(expected):
                self.fetcher.fetch(self.url)
            self.assertEqual(self.hits, 1)
