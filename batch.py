import json
from urllib.request import Request, urlopen

URL = "http://127.0.0.1:8000/processos"
LOTE = [
    "0001843-67.2023.5.01.0246",
    "0001844-67.2026.5.01.0246",
]

for cod in LOTE:
    data = json.dumps({"cod": cod, "status": "IMPORTADO_BATCH"}).encode("utf-8")
    req = Request(
        URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(req) as resp:
        print(resp.status, resp.read().decode("utf-8"))
