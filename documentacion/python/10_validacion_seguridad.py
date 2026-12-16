# =====================================================================
# 10 - VALIDACIÓN Y SEGURIDAD EN PYTHON
# Ejecutar:  python 10_validacion_seguridad.py
# =====================================================================
import hashlib
import hmac
import html
import re
import secrets
import sqlite3
from urllib.parse import urlparse

# REGLA DE ORO: nunca confiar en datos del usuario. Validar en el servidor.

# ---------------------------------------------------------------------
# 1. VALIDAR ENTRADAS
# ---------------------------------------------------------------------
entrada = {"email": " ana@unq.edu.ar ", "edad": "22", "web": "https://unq.edu.ar", "prioridad": 5, "nombre": ""}


def validar_alumno(d: dict) -> dict:
    errores = {}
    email = str(d.get("email", "")).strip()
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        errores["email"] = "Email inválido"

    try:
        edad = int(d.get("edad"))
        if not 17 <= edad <= 99:
            raise ValueError
    except (TypeError, ValueError):
        errores["edad"] = "Edad entre 17 y 99"

    url = urlparse(str(d.get("web", "")))
    if url.scheme not in ("http", "https") or not url.netloc:
        errores["web"] = "URL inválida"

    if d.get("prioridad") not in (1, 2, 3):                 # lista blanca
        errores["prioridad"] = "Prioridad 1, 2 o 3"

    nombre = d.get("nombre")
    if not isinstance(nombre, str) or not nombre.strip():
        errores["nombre"] = "Obligatorio"
    elif len(nombre) > 100:
        errores["nombre"] = "Máximo 100 caracteres"
    return errores


print(validar_alumno(entrada))
print(bool(re.fullmatch(r"\d{7,8}", "30123456")))            # DNI
# En proyectos reales: pydantic (FastAPI lo usa), marshmallow, WTForms.

# ---------------------------------------------------------------------
# 2. INYECCIÓN SQL -> parámetros
# ---------------------------------------------------------------------
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, clave_hash TEXT, rol TEXT)")

ataque = "' OR '1'='1"
print("SQL vulnerable:", f"SELECT * FROM usuarios WHERE usuario = '{ataque}'")   # NUNCA f-strings en SQL
print("Con parámetros:", len(conn.execute("SELECT * FROM usuarios WHERE usuario = ?", (ataque,)).fetchall()))

pedida = "titulo; DROP TABLE x"
columna = pedida if pedida in ("id", "titulo", "prioridad") else "id"   # lista blanca para ORDER BY
print(f"ORDER BY {columna}")

# ---------------------------------------------------------------------
# 3. XSS -> escapar al generar HTML
# ---------------------------------------------------------------------
comentario = '<script>alert("te robo la sesión")</script>'
print(html.escape(comentario))
# Flask/Jinja2 escapa automáticamente {{ variable }} en las plantillas.
# Peligroso: {{ variable | safe }} o Markup() con datos del usuario.

# ---------------------------------------------------------------------
# 4. CONTRASEÑAS -> hash lento con salt
# ---------------------------------------------------------------------
def hashear(clave: str) -> str:
    salt = secrets.token_bytes(16)
    h = hashlib.scrypt(clave.encode(), salt=salt, n=2**14, r=8, p=1)
    return salt.hex() + ":" + h.hex()


def verificar(clave: str, guardado: str) -> bool:
    salt_hex, hash_hex = guardado.split(":")
    h = hashlib.scrypt(clave.encode(), salt=bytes.fromhex(salt_hex), n=2**14, r=8, p=1)
    return hmac.compare_digest(h.hex(), hash_hex)          # comparación en tiempo constante


conn.execute("INSERT INTO usuarios (usuario, clave_hash, rol) VALUES (?, ?, ?)", ("ana", hashear("MiClave123"), "admin"))


def login(usuario: str, clave: str) -> bool:
    fila = conn.execute("SELECT clave_hash FROM usuarios WHERE usuario = ?", (usuario,)).fetchone()
    return fila is not None and verificar(clave, fila[0])


print(login("ana", "MiClave123"), login("ana", "otra"), login("nadie", "x"))
# En la práctica: werkzeug.security (viene con Flask)
#   from werkzeug.security import generate_password_hash, check_password_hash
# o bcrypt / argon2-cffi.

# ---------------------------------------------------------------------
# 5. SESIONES / AUTENTICACIÓN EN FLASK (comentado)
# ---------------------------------------------------------------------
# app.secret_key = os.environ["SECRET_KEY"]
# from flask import session, abort
# @app.post("/login")
# def hacer_login():
#     if login(request.form["usuario"], request.form["clave"]):
#         session["usuario"] = request.form["usuario"]
#         return redirect("/")
#     return "Credenciales inválidas", 401
#
# def requiere_login(f):                        # decorador
#     @functools.wraps(f)
#     def envoltura(*args, **kwargs):
#         if "usuario" not in session:
#             abort(401)
#         return f(*args, **kwargs)
#     return envoltura
#
# @app.delete("/tickets/<int:id_>")
# @requiere_login
# def borrar(id_): ...

# ---------------------------------------------------------------------
# 6. Tokens aleatorios seguros
# ---------------------------------------------------------------------
print(secrets.token_hex(32))     # NO usar random para seguridad (es predecible)

# ---------------------------------------------------------------------
# 7. Otras buenas prácticas
# ---------------------------------------------------------------------
# - Secretos en variables de entorno: os.environ.get("DB_PASSWORD") (.env + .gitignore).
# - debug=False en producción (el debugger de Flask permite ejecutar código).
# - No mostrar trazas al usuario; usar logging.
# - Entornos virtuales (python -m venv venv) y dependencias fijadas en requirements.txt.
# - pip-audit para revisar vulnerabilidades.
conn.close()
