# =====================================================================
# 09 - HTTP Y API REST EN PYTHON
# Versión con http.server (incluido, sin instalar nada) para ver qué pasa
# por debajo. Al final: la misma API con Flask (lo que se usa en la práctica).
#
# Ejecutar:   python 09_http_api.py
# Probar (PowerShell: curl.exe):
#   curl http://localhost:8001/tickets
#   curl -X POST http://localhost:8001/tickets -H "Content-Type: application/json" -d "{\"titulo\":\"Wifi\",\"prioridad\":1}"
#   curl -X PUT http://localhost:8001/tickets/1 -H "Content-Type: application/json" -d "{\"estado\":\"cerrado\"}"
#   curl -X DELETE http://localhost:8001/tickets/1
#
# Conceptos HTTP (métodos, códigos, REST): ver encabezado de php/09_http_api.php
# =====================================================================
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

# "Base de datos" en memoria para enfocarnos en HTTP
tickets: list[dict] = []
proximo_id = 1


def validar(d: dict, parcial: bool = False) -> dict:
    errores = {}
    if not parcial or "titulo" in d:
        if not isinstance(d.get("titulo"), str) or not d["titulo"].strip():
            errores["titulo"] = "Obligatorio"
    if "prioridad" in d and d["prioridad"] not in (1, 2, 3):
        errores["prioridad"] = "Debe ser 1, 2 o 3"
    if "estado" in d and d["estado"] not in ("abierto", "en_curso", "cerrado"):
        errores["estado"] = "Estado inválido"
    return errores


class Handler(BaseHTTPRequestHandler):
    # --- helpers ---------------------------------------------------
    def responder(self, codigo: int, datos=None):
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")    # CORS
        self.end_headers()
        if datos is not None:
            self.wfile.write(json.dumps(datos, ensure_ascii=False).encode("utf-8"))

    def leer_body(self) -> dict:
        largo = int(self.headers.get("Content-Length", 0))
        crudo = self.rfile.read(largo) if largo else b"{}"
        return json.loads(crudo)          # puede lanzar JSONDecodeError

    def ruta(self):
        url = urlparse(self.path)
        partes = [p for p in url.path.split("/") if p]       # "/tickets/5" -> ["tickets","5"]
        id_ = int(partes[1]) if len(partes) > 1 and partes[1].isdigit() else None
        return partes, id_, parse_qs(url.query)

    def buscar(self, id_):
        return next((t for t in tickets if t["id"] == id_), None)

    # --- métodos HTTP ----------------------------------------------
    def do_GET(self):
        partes, id_, query = self.ruta()
        if not partes or partes[0] != "tickets":
            return self.responder(404, {"error": "Ruta no encontrada"})
        if id_ is None:                                       # GET /tickets?estado=...
            estado = query.get("estado", [None])[0]
            return self.responder(200, [t for t in tickets if not estado or t["estado"] == estado])
        t = self.buscar(id_)                                  # GET /tickets/:id
        self.responder(200, t) if t else self.responder(404, {"error": "No existe"})

    def do_POST(self):
        global proximo_id
        partes, id_, _ = self.ruta()
        if partes != ["tickets"]:
            return self.responder(404, {"error": "Ruta no encontrada"})
        try:
            d = self.leer_body()
        except json.JSONDecodeError:
            return self.responder(400, {"error": "JSON inválido"})
        errores = validar(d)
        if errores:
            return self.responder(422, {"errores": errores})
        nuevo = {"id": proximo_id, "titulo": d["titulo"].strip(),
                 "prioridad": d.get("prioridad", 3), "estado": "abierto"}
        proximo_id += 1
        tickets.append(nuevo)
        self.responder(201, nuevo)

    def do_PUT(self):
        _, id_, _ = self.ruta()
        t = self.buscar(id_)
        if not t:
            return self.responder(404, {"error": "No existe"})
        try:
            d = self.leer_body()
        except json.JSONDecodeError:
            return self.responder(400, {"error": "JSON inválido"})
        errores = validar(d, parcial=True)
        if errores:
            return self.responder(422, {"errores": errores})
        for campo in ("titulo", "prioridad", "estado"):      # lista blanca
            if campo in d:
                t[campo] = d[campo]
        self.responder(200, t)

    def do_DELETE(self):
        _, id_, _ = self.ruta()
        t = self.buscar(id_)
        if not t:
            return self.responder(404, {"error": "No existe"})
        tickets.remove(t)
        self.responder(204)


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 8001))
    print(f"API escuchando en http://localhost:{puerto}")
    HTTPServer(("localhost", puerto), Handler).serve_forever()

# =====================================================================
# LO MISMO CON FLASK  (pip install flask)
# =====================================================================
# from flask import Flask, request, jsonify, render_template
# app = Flask(__name__)
#
# @app.get("/tickets")
# def listar():
#     estado = request.args.get("estado")              # ?estado=...
#     return jsonify([t for t in tickets if not estado or t["estado"] == estado])
#
# @app.get("/tickets/<int:id_>")
# def obtener(id_):
#     t = next((t for t in tickets if t["id"] == id_), None)
#     return (t, 200) if t else ({"error": "No existe"}, 404)
#
# @app.post("/tickets")
# def crear():
#     d = request.get_json(silent=True) or {}
#     if errores := validar(d):
#         return {"errores": errores}, 422
#     ...
#     return nuevo, 201
#
# @app.delete("/tickets/<int:id_>")
# def borrar(id_):
#     ...
#     return "", 204
#
# @app.get("/")
# def inicio():
#     return render_template("index.html")             # HTML desde la carpeta templates/
#
# if __name__ == "__main__":
#     app.run(debug=True)                               # http://localhost:5000
#
# Otras opciones: FastAPI (moderno, valida con type hints) y Django (completo, con ORM y admin).
