"""Walking skeleton: a healthcheck HTTP server.

This is the foundation-mode pipe — it proves boot → serve → deploy works end
to end. It is not a feature; the first feature slice replaces or extends it
only after an approved gate-1 spec (see specs/README.md).
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from app import __version__


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/health":
            self.send_error(404)
            return
        body = json.dumps({"status": "ok", "app": "app", "version": __version__}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        pass  # per-request access logs are noise for a healthcheck endpoint


def make_server(host: str, port: int) -> HTTPServer:
    return HTTPServer((host, port), HealthHandler)
