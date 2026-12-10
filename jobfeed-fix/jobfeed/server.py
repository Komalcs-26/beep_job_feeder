"""GET /jobs?city=Pune&q=analyst[&all=1]  ->  JSON, newest first. No dependencies.
Run: python -m jobfeed.server  (PORT env var optional)"""
import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs
from jobfeed.feed import load, search

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlsplit(self.path)
        if u.path != "/jobs":
            return self._send(404, {"error": "not found"})
        p = parse_qs(u.query)
        one = lambda k: (p.get(k) or [None])[0]
        jobs = search(load(), city=one("city"), role_contains=one("q"),
                      fresher_only=one("all") not in ("1", "true"))
        self._send(200, jobs)
    def _send(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    HTTPServer(("", int(os.environ.get("PORT", 8000))), Handler).serve_forever()
