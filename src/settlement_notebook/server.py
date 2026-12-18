"""Local HTTP server: page + JSON API on 127.0.0.1 only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import scenario, demo
from .web import PAGE
PORT=20620
def make_handler():
    class H(BaseHTTPRequestHandler):
        def log_message(self,*a): pass
        def _send(self,code,body,ctype="application/json"):
            data=body if isinstance(body,bytes) else body.encode()
            self.send_response(code); self.send_header("Content-Type",ctype)
            self.send_header("Content-Length",str(len(data))); self.end_headers()
            self.wfile.write(data)
        def do_GET(self):
            if self.path=="/": self._send(200,PAGE,"text/html; charset=utf-8")
            elif self.path=="/api/health":
                self._send(200,json.dumps({"ok":True,"agente":"ara2062","porta":PORT}))
            elif self.path=="/api/demo": self._send(200,json.dumps(demo()))
            else: self._send(404,json.dumps({"error":"not found"}))
        def do_POST(self):
            if self.path!="/api/scenario":
                return self._send(404,json.dumps({"error":"not found"}))
            try:
                n=int(self.headers.get("Content-Length") or 0)
                data=json.loads(self.rfile.read(n) or b"{}")
                self._send(200,json.dumps(scenario(data)))
            except Exception as e:
                self._send(400,json.dumps({"error":str(e)}))
    return H
def serve(port=PORT):
    srv=ThreadingHTTPServer(("127.0.0.1",port),make_handler())
    print(f"ARA 2062 at http://127.0.0.1:{port}")
    srv.serve_forever()
