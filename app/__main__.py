import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit

from motion import speed


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        req = urlsplit(self.path)
        if req.path not in ("/health", "/speed"):
            self.send_error(404)
            return
        try:
            x = float(parse_qs(req.query).get("x", ["0"])[0])
            result = {"version": os.getenv("VERSION", "local"), "speed": speed(x)}
        except ValueError:
            self.send_error(400)
            return
        data = json.dumps(result).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    HTTPServer(("", 8080), Handler).serve_forever()
