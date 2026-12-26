from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

PORT = int(os.getenv("LAB6_PORT", "8080"))
BASE = Path(__file__).parent
PAGES = {"/": "index.html", "/admin": "admin.html"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        page = PAGES.get(self.path.split("?")[0])
        text = (BASE / page).read_text(encoding="utf8") if page else "404 Not Found"
        data = text.encode("utf8")
        self.send_response(200 if page else 404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", PORT), Handler) as server:
        print("Server listening", server.server_address, flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
