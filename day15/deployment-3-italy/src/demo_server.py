"""Minimal demo server exposing /health and /summary."""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from score import load_rows, summarize

from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = {"status": "ok"}
        elif self.path == "/summary":
            body = summarize(load_rows())
        else:
            self.send_response(404)
            self.end_headers()
            return
        data = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8093)
    args = ap.parse_args()
    httpd = HTTPServer(("0.0.0.0", args.port), Handler)
    print(f"listening on {args.port}")
    httpd.serve_forever()


if __name__ == "__main__":
    main()
