"""Serve only the three synthetic HTML fixtures on loopback; stdlib only."""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

CATALOG = Path(__file__).resolve().parent / "catalog"
ROUTES = {"/": "page-1.html", "/page-1.html": "page-1.html", "/page-2.html": "page-2.html", "/dynamic.html": "dynamic.html"}


class CatalogHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        name = ROUTES.get(urlsplit(self.path).path)
        if name is None:
            self.send_error(404, "Only synthetic fixture pages are served")
            return
        data = (CATALOG / name).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=4751)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), CatalogHandler) as server:
        print(f"Synthetic fixture: http://127.0.0.1:{server.server_port}/page-1.html", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
