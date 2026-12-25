from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock
import json
import os

request_counts = Counter()
lock = Lock()

class Handler(BaseHTTPRequestHandler):
    def send_body(self, status, body, content_type="application/json"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/metrics":
            with lock:
                lines = ["# HELP http_requests_total Completed HTTP GET requests.",
                         "# TYPE http_requests_total counter"]
                for (route, status), count in sorted(request_counts.items()):
                    lines.append(f'http_requests_total{{route="{route}",status="{status}"}} {count}')
            self.send_body(200, ("\n".join(lines) + "\n").encode(), "text/plain; version=0.0.4")
            return
        known_routes = {"/", "/healthz", "/readyz"}
        route = path if path in known_routes else "other"
        status = 200 if path in known_routes else 404
        if path in ("/healthz", "/readyz"):
            body = {"status": "ok"}
        elif path == "/":
            body = {"service": "devops-lab", "version": os.getenv("APP_VERSION", "local")}
        else:
            body = {"error": "not found"}
        with lock:
            request_counts[(route, status)] += 1
        self.send_body(status, json.dumps(body).encode())

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", "8080"))), Handler).serve_forever()
