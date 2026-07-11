import os

from app.health import make_server


def main() -> None:
    host = os.environ.get("HOST", "0.0.0.0")  # nosec B104 — container needs all interfaces
    port = int(os.environ.get("PORT", "8080"))
    server = make_server(host, port)
    print(f"app listening on {host}:{port} (healthcheck at /health)", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
