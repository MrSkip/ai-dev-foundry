"""End-to-end test for the walking skeleton: boot the server, hit /health.

This file is the pack's exemplar — the one to imitate when writing new tests:
hermetic (OS-assigned port, no shared state, no real network), driving the
real surface rather than mocks, one behavior per test.
"""

import json
import threading
import urllib.error
import urllib.request
from collections.abc import Generator
from contextlib import contextmanager
from http.server import HTTPServer

from app import __version__
from app.health import make_server


@contextmanager
def running_server() -> Generator[HTTPServer]:
    server = make_server("127.0.0.1", 0)  # OS-assigned free port
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield server
    finally:
        server.shutdown()


def test_health_endpoint_end_to_end() -> None:
    with running_server() as server:
        port = server.server_address[1]
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=5) as resp:
            assert resp.status == 200
            body = json.loads(resp.read())
    assert body == {"status": "ok", "service": "<project-name>", "version": __version__}


def test_unknown_path_is_404() -> None:
    with running_server() as server:
        port = server.server_address[1]
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/nope", timeout=5)
            raise AssertionError("expected HTTP 404")
        except urllib.error.HTTPError as err:
            assert err.code == 404
