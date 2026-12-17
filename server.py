"""Servidor do painel: entrega o index.html e repassa os sensores do LibreHardwareMonitor.

Uso: python server.py   ->  abre http://localhost:8000
"""
import http.server
import os
import urllib.request

LHM_URL = "http://localhost:8085/data.json"  # servidor web do LibreHardwareMonitor
PORTA = 8000
PASTA = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=PASTA, **kwargs)

    def do_GET(self):
        if self.path.startswith("/data.json"):
            try:
                with urllib.request.urlopen(LHM_URL, timeout=2) as r:
                    corpo = r.read()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(corpo)
            except Exception:
                self.send_response(502)
                self.end_headers()
            return
        super().do_GET()

    def log_message(self, *args):
        pass  # sem log no terminal


if __name__ == "__main__":
    print(f"Painel rodando em http://localhost:{PORTA}  (Ctrl+C para parar)")
    http.server.ThreadingHTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
