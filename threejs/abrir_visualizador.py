"""Abre o visualizador da biblioteca no navegador.
Uso: python threejs/abrir_visualizador.py   (ou pelo Python do Blender)
Sobe um servidor local na porta 8765 servindo a pasta do projeto e abre
http://localhost:8765/threejs/visualizar.html  — deixe esta janela aberta enquanto usa (Ctrl+C para parar)."""
import http.server, socketserver, os, sys, threading, webbrowser, functools
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTA = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
URL = f"http://localhost:{PORTA}/threejs/visualizar.html"
class SemCache(http.server.SimpleHTTPRequestHandler):
    """sempre entrega a versão atual dos arquivos (modelos novos aparecem sem limpar o cache do navegador)"""
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, max-age=0")
        super().end_headers()


Handler = functools.partial(SemCache, directory=ROOT)
SemCache.extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript", ".glb": "model/gltf-binary", ".hdr": "application/octet-stream"}
socketserver.TCPServer.allow_reuse_address = True
try:
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", PORTA), Handler)
except OSError:
    print("Servidor já está rodando; abrindo o navegador."); webbrowser.open(URL); sys.exit(0)
print("Visualizador em", URL)
threading.Timer(0.8, lambda: webbrowser.open(URL)).start()
srv.serve_forever()
