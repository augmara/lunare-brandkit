"""Local helper for Firefly: serves reference PNGs with CORS and accepts PUT of result images. 127.0.0.1 only."""
import http.server, os, sys
REFS = sys.argv[1]; RAW = sys.argv[2]
class H(http.server.BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Access-Control-Allow-Methods', 'GET, PUT, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*'); self.send_header('Access-Control-Allow-Private-Network', 'true')
    def do_OPTIONS(self): self.send_response(204); self._cors(); self.end_headers()
    def do_GET(self):
        name = os.path.basename(self.path.split('?')[0]); p = os.path.join(REFS, name)
        if not os.path.isfile(p): self.send_response(404); self._cors(); self.end_headers(); return
        b = open(p, 'rb').read(); self.send_response(200); self._cors(); self.send_header('Content-Type', 'image/png'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_PUT(self):
        name = os.path.basename(self.path.split('?')[0]); n = int(self.headers.get('Content-Length', 0)); b = self.rfile.read(n)
        open(os.path.join(RAW, name), 'wb').write(b); self.send_response(200); self._cors(); self.end_headers(); self.wfile.write(b'ok')
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(('127.0.0.1', 8791), H).serve_forever()
