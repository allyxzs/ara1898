import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze
from .web import PAGE

class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1898", "porta": 18980})
        elif self.path == "/api/demo":
            self._json(200, analyze())
        elif self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
        else:
            self._json(404, {"error": "not found"})
    def do_POST(self):
        if self.path != "/api/search":
            self._json(404, {"error": "not found"}); return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, analyze(data.get("entries"), data.get("query", ""), data.get("category", "")))
        except Exception as e:
            self._json(400, {"error": str(e)})
    def log_message(self, *a):
        pass

def make_server(port=18980):
    return HTTPServer(("127.0.0.1", port), Handler)

def serve():
    print("ARA 1898 Travel Glossary Trilingual at http://127.0.0.1:18980")
    make_server().serve_forever()
