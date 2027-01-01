import json
import os
import sys
import threading
import time
import unittest
import urllib.request
import urllib.error

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import demo_server
from http.server import HTTPServer

class TestDemo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.port = 8193
        cls.httpd = HTTPServer(("127.0.0.1", cls.port), demo_server.Handler)
        cls.t = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.t.start()
        time.sleep(0.5)

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def test_health(self):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/health") as r:
            body = json.loads(r.read())
        self.assertEqual(body["status"], "ok")

    def test_summary(self):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/summary") as r:
            body = json.loads(r.read())
        self.assertEqual(body["n"], 7)

    def test_404(self):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{self.port}/nope")
            self.fail("expected 404")
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 404)

if __name__ == "__main__":
    unittest.main()
