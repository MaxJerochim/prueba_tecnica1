# =====================================================================
# 06 - BASE DE DATOS EN PYTHON (sqlite3, viene incluido)
# La API (DB-API 2.0) es casi igual para MySQL (pymysql / mysql-connector)
# y PostgreSQL (psycopg). Cambia el placeholder: sqlite usa ? y MySQL/Postgres %s.
# Ejecutar:  python 06_base_de_datos.py
# =====================================================================
import sqlite3

# ---------------------------------------------------------------------
# 1. CONEXIÓN
# ---------------------------------------------------------------------
conn = sqlite3.connect(":memory:")          # o sqlite3.connect("app.db")
conn.row_factory = sqlite3.Row              # filas accesibles por nombre: fila["nombre"]
conn.execute("PRAGMA foreign_keys = ON")    # en SQLite las FK vienen desactivadas

# ---------------------------------------------------------------------
# 2. CREAR TABLAS
# ---------------------------------------------------------------------
conn.executescript("""
    CREATE TABLE carreras (
        id     INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL UNIQUE
    );
    CREATE TABLE alumnos (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre     TEXT NOT NULL,
        email      TEXT UNIQUE,
        nota       INTEGER CHECK (nota BETWEEN 1 AND 10),
        carrera_id INTEGER REFERENCES carreras(id)
    );
""")

# ---------------------------------------------------------------------
# 3. INSERT con parámetros (evitan inyección SQL)
# ---------------------------------------------------------------------
# NUNCA:  conn.execute(f"INSERT ... VALUES ('{nombre}')")
conn.executemany("INSERT INTO carreras (nombre) VALUES (?)",
                 [("Informática",), ("Música",), ("Biotecnología",)])   # ojo: tuplas de 1 elemento

alumnos = [
    ("Ana", "ana@unq.edu.ar", 8, 1),
    ("Luis", "luis@unq.edu.ar", 5, 2),
    ("Sofía", "sofia@unq.edu.ar", 9, 1),
]
conn.executemany("INSERT INTO alumnos (nombre, email, nota, carrera_id) VALUES (?, ?, ?, ?)", alumnos)

# Parámetros con nombre
cur = conn.execute(
    "INSERT INTO alumnos (nombre, email, nota, carrera_id) VALUES (:nombre, :email, :nota, :carrera)",
    {"nombre": "Pedro", "email": "pedro@unq.edu.ar", "nota": 3, "carrera": 1},
)
print("Último id:", cur.lastrowid)
conn.commit()     # ¡en Python hay que confirmar los cambios!

# ---------------------------------------------------------------------
# 4. SELECT
# ---------------------------------------------------------------------
cur = conn.execute("SELECT nombre, nota FROM alumnos WHERE nota >= ? ORDER BY nota DESC", (4,))
for fila in cur.fetchall():                      # lista de filas
    print(f"{fila['nombre']}: {fila['nota']}")

ana = conn.execute("SELECT * FROM alumnos WHERE email = ?", ("ana@unq.edu.ar",)).fetchone()   # una o None
print(dict(ana))

total = conn.execute("SELECT COUNT(*) FROM alumnos").fetchone()[0]
print("Total alumnos:", total)

# ---------------------------------------------------------------------
# 5. JOIN, GROUP BY, HAVING, subconsultas
# ---------------------------------------------------------------------
resumen = conn.execute("""
    SELECT c.nombre AS carrera,
           COUNT(a.id)           AS cantidad,
           ROUND(AVG(a.nota), 2) AS promedio
    FROM carreras c
    LEFT JOIN alumnos a ON a.carrera_id = c.id
    GROUP BY c.id, c.nombre
    ORDER BY cantidad DESC
""").fetchall()
for f in resumen:
    print(f"{f['carrera']}: {f['cantidad']} alumnos, promedio {f['promedio']}")

print([dict(f) for f in conn.execute(
    "SELECT carrera_id, COUNT(*) AS cant FROM alumnos GROUP BY carrera_id HAVING COUNT(*) > 1")])
print([dict(f) for f in conn.execute(
    "SELECT nombre, nota FROM alumnos WHERE nota > (SELECT AVG(nota) FROM alumnos)")])

# ---------------------------------------------------------------------
# 6. UPDATE y DELETE (rowcount = filas afectadas)
# ---------------------------------------------------------------------
cur = conn.execute("UPDATE alumnos SET nota = ? WHERE nombre = ?", (4, "Pedro"))
print("Actualizadas:", cur.rowcount)
cur = conn.execute("DELETE FROM alumnos WHERE id = ?", (2,))
print("Borradas:", cur.rowcount)
conn.commit()

# ---------------------------------------------------------------------
# 7. TRANSACCIONES con "with": commit si todo sale bien, rollback si hay excepción
# ---------------------------------------------------------------------
try:
    with conn:
        conn.execute("INSERT INTO alumnos (nombre, email, nota, carrera_id) VALUES (?, ?, ?, ?)",
                     ("Laura", "laura@unq.edu.ar", 7, 1))
        conn.execute("INSERT INTO alumnos (nombre, email, nota, carrera_id) VALUES (?, ?, ?, ?)",
                     ("Copia", "ana@unq.edu.ar", 7, 1))     # email duplicado
except sqlite3.IntegrityError as e:
    print("Transacción cancelada:", e)
print("Alumnos:", conn.execute("SELECT COUNT(*) FROM alumnos").fetchone()[0])   # Laura tampoco quedó

conn.close()

# ---------------------------------------------------------------------
# 8. Otras bases
# ---------------------------------------------------------------------
# MySQL:   pip install pymysql
#   conn = pymysql.connect(host="localhost", user="root", password="", database="unq",
#                          cursorclass=pymysql.cursors.DictCursor)
#   with conn.cursor() as cur:
#       cur.execute("SELECT * FROM alumnos WHERE nota >= %s", (4,))
#       filas = cur.fetchall()
#   conn.commit()
# MongoDB (NoSQL):  pip install pymongo
#   col = MongoClient()["unq"]["alumnos"]
#   col.insert_one({"nombre": "Ana", "materias": ["Objetos", "BD"]})
#   list(col.find({"nota": {"$gte": 4}}))
# ORM (como Hibernate): SQLAlchemy, o el ORM de Django.
