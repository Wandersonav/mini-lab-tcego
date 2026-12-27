from http.server import BaseHTTPRequestHandler, HTTPServer
import json

PROCESSOS = [{"cod": "0001842-67.2017.5.01.0246", "status": "EM_ANALISE"}]


class ApiHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        self.send_response(code)
        self.send_header("Access-Control-Allow-Origin", "*")  # CORS p/ navegador
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        if code == 204:
            self.end_headers()  # 204 No Content NAO deve enviar corpo!
            return
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send_json(204, None)  # preflight CORS

    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            with open("index.html", "rb") as f:
                html = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
        elif self.path == "/layout.css":
            with open("layout.css", "rb") as f:
                css = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/css; charset=utf-8")
            self.send_header("Content-Length", str(len(css)))
            self.end_headers()
            self.wfile.write(css)
        elif self.path == "/processos":
            self._send_json(200, PROCESSOS)  # 200 OK
        else:
            self._send_json(404, {"erro": "Rota não encontrada"})

    def do_POST(self):
        if self.path != "/processos":
            return self._send_json(404, {"erro": "Rota não encontrada"})
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            cod = str(body.get("cod", "")).strip()
            if not cod:
                return self._send_json(400, {"erro": "Campo 'cod' obrigatório"})
            novo = {"cod": cod, "status": str(body.get("status", "NOVO")).strip()}
            PROCESSOS.append(novo)
            self._send_json(201, novo)  # 201 Created
        except Exception as e:
            self._send_json(400, {"erro": f"JSON inválido: {e}"})


if __name__ == "__main__":
    print("Python API rodando em http://127.0.0.1:8000/processos (Ctrl+C para parar)")
    HTTPServer(("127.0.0.1", 8000), ApiHandler).serve_forever()
