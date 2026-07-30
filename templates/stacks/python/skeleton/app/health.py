"""Walking skeleton: a healthcheck HTTP server.

Scaffolding, not an exemplar. It proves boot → serve → deploy works end to end
on Day 1, and that is all it is for; the first feature slice is expected to
replace it (stdlib http.server is single-threaded and not a production server)
once an approved gate-1 spec exists — see specs/README.md.

Do not imitate this module's design in product code. The file worth copying in
this pack is tests/test_health.py.
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from app import __version__


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/health":
            self.send_error(404)
            return
        body = json.dumps(
            {"status": "ok", "service": "<project-name>", "version": __version__}
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        pass  # per-request access logs are noise for a healthcheck endpoint


def make_server(host: str, port: int) -> HTTPServer:
    return HTTPServer((host, port), HealthHandler)
