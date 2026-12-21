"""Vê o site no computador.  Uso:  python FONTE/servidor.py [porta]   (padrão 4417)"""
import os, re, socket, sys, threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
RAIZ = str(Path(__file__).resolve().parent.parent)


class Servidor(ThreadingHTTPServer):
    request_queue_size = 256  # o navegador abre muitas conexões de uma vez
    daemon_threads = True
    allow_reuse_address = False  # no Windows, evita dois servidores na mesma porta


class ServidorV6(Servidor):
    address_family = socket.AF_INET6


class S(SimpleHTTPRequestHandler):
    """Endereços sem .html e vídeo em partes, como na hospedagem."""
    protocol_version = "HTTP/1.1"
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".webp": "image/webp", ".woff2": "font/woff2", ".mp4": "video/mp4", ".js": "text/javascript", ".webmanifest": "application/manifest+json"}

    def send_head(self):
        c = self.path.split("?")[0].split("#")[0]
        if c != "/" and "." not in c.rsplit("/", 1)[-1]:
            self.path = c.rstrip("/") + ".html"
        arq = self.translate_path(self.path)
        if not os.path.exists(arq):
            b = open(os.path.join(RAIZ, "404.html"), "rb"); self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", str(os.fstat(b.fileno()).st_size)); self.end_headers(); return b
        m = re.match(r"bytes=(\d+)-(\d*)$", self.headers.get("Range", ""))
        if m and os.path.isfile(arq):
            t = os.path.getsize(arq); a = int(m[1]); z = min(int(m[2] or t - 1), t - 1)
            if a <= z:
                import io
                with open(arq, "rb") as f: f.seek(a); dado = f.read(z - a + 1)
                self.send_response(206); self.send_header("Content-Type", self.guess_type(arq)); self.send_header("Accept-Ranges", "bytes"); self.send_header("Content-Range", f"bytes {a}-{z}/{t}"); self.send_header("Content-Length", str(len(dado))); self.end_headers(); return io.BytesIO(dado)
        return super().send_head()

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache"); super().end_headers()

    def log_message(self, *a): pass


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 4417
    fabrica = partial(S, directory=RAIZ)
    principal = Servidor(("127.0.0.1", porta), fabrica)
    try:  # "localhost" pode resolver primeiro para IPv6
        threading.Thread(target=ServidorV6(("::1", porta), fabrica).serve_forever, daemon=True).start()
    except OSError:
        pass
    print(f"Site em http://localhost:{porta}", flush=True)
    principal.serve_forever()
