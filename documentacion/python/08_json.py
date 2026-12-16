# =====================================================================
# 08 - JSON EN PYTHON (módulo json, incluido)
#   dict -> objeto JSON    list -> array    None -> null    True -> true
# Ejecutar:  python 08_json.py
# =====================================================================
import json
import os
import tempfile
from dataclasses import asdict, dataclass
from datetime import datetime

# ---------------------------------------------------------------------
# 1. Python -> JSON (json.dumps = "dump string")
# ---------------------------------------------------------------------
alumno = {
    "nombre": "Sofía",
    "edad": 22,
    "activo": True,
    "materias": ["Objetos 1", "Bases de Datos"],
    "tutor": None,
}
print(json.dumps(alumno))                                  # acentos escapados
print(json.dumps(alumno, indent=2, ensure_ascii=False))    # legible y con acentos

# ---------------------------------------------------------------------
# 2. JSON -> Python (json.loads = "load string")
# ---------------------------------------------------------------------
texto = '{"id": 7, "titulo": "No anda el wifi", "tags": ["red", "urgente"], "cerrado": false}'
ticket = json.loads(texto)
print(ticket["titulo"], ticket["tags"][1], ticket["cerrado"], type(ticket))

# ---------------------------------------------------------------------
# 3. Errores
# ---------------------------------------------------------------------
try:
    json.loads('{"id": 7, "titulo": }')
except json.JSONDecodeError as e:
    print("JSON inválido:", e.msg, "en la posición", e.pos)

# Tipos que json NO sabe convertir solo: datetime, set, objetos propios, Decimal
try:
    json.dumps({"fecha": datetime(2026, 12, 21)})
except TypeError as e:
    print("TypeError:", e)

# Solución: parámetro default
print(json.dumps({"fecha": datetime(2026, 12, 21, 9, 0)}, default=lambda o: o.isoformat()))


# ---------------------------------------------------------------------
# 4. Objetos propios <-> JSON
# ---------------------------------------------------------------------
@dataclass
class Ticket:
    id: int
    titulo: str
    estado: str

    def a_dict(self) -> dict:          # qué se expone
        return asdict(self)

    @classmethod
    def desde_json(cls, texto: str) -> "Ticket":
        d = json.loads(texto)
        faltantes = [c for c in ("id", "titulo", "estado") if c not in d]
        if faltantes:
            raise ValueError(f"Faltan campos: {faltantes}")
        return cls(int(d["id"]), d["titulo"], d["estado"])


tickets = [Ticket(1, "Impresora", "abierto"), Ticket(2, "Wifi", "cerrado")]
print(json.dumps([t.a_dict() for t in tickets], ensure_ascii=False))
t = Ticket.desde_json('{"id": 3, "titulo": "SIU", "estado": "en_curso"}')
print(t)

# ---------------------------------------------------------------------
# 5. Archivos JSON (json.dump / json.load, sin la "s")
# ---------------------------------------------------------------------
ruta = os.path.join(tempfile.gettempdir(), "config.json")
with open(ruta, "w", encoding="utf-8") as f:
    json.dump({"debug": True, "version": "1.0"}, f, indent=2)
with open(ruta, encoding="utf-8") as f:
    config = json.load(f)
print("Versión:", config["version"])
os.remove(ruta)

# ---------------------------------------------------------------------
# 6. Consumir una API JSON
# ---------------------------------------------------------------------
# Con la librería estándar:
#   from urllib.request import urlopen
#   with urlopen("https://api.ejemplo.com/tickets") as r:
#       datos = json.load(r)
# Con requests (pip install requests), lo más usado:
#   r = requests.get("http://localhost:5000/tickets", timeout=5)
#   r.raise_for_status()
#   datos = r.json()
#   r = requests.post("http://localhost:5000/tickets", json={"titulo": "Wifi", "prioridad": 1})
