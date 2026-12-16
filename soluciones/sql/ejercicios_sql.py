# =====================================================================
# SOLUCIÓN - EJERCICIOS DE SQL (12 consultas)
# Escribí cada consulta entre las comillas triples de CONSULTA_N y ejecutá:
#     python ejercicios_sql.py
# Se usa SQLite (viene con Python): el SQL es estándar y sirve igual para MySQL.
#
# TABLAS (los datos están más abajo, en DATOS):
#   carreras (id, nombre)
#   alumnos  (id, nombre, email, carrera_id, anio_ingreso)
#   materias (id, nombre)
#   notas    (alumno_id, materia_id, nota)
#
# Respetá las columnas y el ORDER BY que pide cada enunciado,
# porque el test compara fila por fila.
# =====================================================================
import sqlite3

# ---------------------------------------------------------------------
# 1. Nombre y email de todos los alumnos, ordenados por nombre (A-Z).
# ---------------------------------------------------------------------
CONSULTA_1 = """
SELECT nombre, email FROM alumnos ORDER BY nombre
"""

# ---------------------------------------------------------------------
# 2. Nombre de los alumnos que ingresaron en 2024 o después,
#    ordenados por año de ingreso y luego por nombre.
# ---------------------------------------------------------------------
CONSULTA_2 = """
SELECT nombre FROM alumnos WHERE anio_ingreso >= 2024 ORDER BY anio_ingreso, nombre
"""

# ---------------------------------------------------------------------
# 3. Nombre del alumno y nombre de su carrera (columnas: alumno, carrera),
#    ordenado por nombre del alumno.            (JOIN)
# ---------------------------------------------------------------------
CONSULTA_3 = """
SELECT a.nombre AS alumno, c.nombre AS carrera
FROM alumnos a
JOIN carreras c ON c.id = a.carrera_id
ORDER BY a.nombre
"""

# ---------------------------------------------------------------------
# 4. Cantidad de alumnos por carrera, INCLUYENDO carreras sin alumnos
#    (columnas: carrera, cantidad). Ordenado por cantidad desc y luego carrera.
#                                               (LEFT JOIN + GROUP BY)
# ---------------------------------------------------------------------
CONSULTA_4 = """
SELECT c.nombre AS carrera, COUNT(a.id) AS cantidad
FROM carreras c
LEFT JOIN alumnos a ON a.carrera_id = c.id
GROUP BY c.id, c.nombre
ORDER BY cantidad DESC, carrera
"""

# ---------------------------------------------------------------------
# 5. Promedio de notas de cada alumno que tenga notas
#    (columnas: nombre, promedio redondeado a 2 decimales),
#    ordenado por promedio desc.                (JOIN + GROUP BY + AVG + ROUND)
# ---------------------------------------------------------------------
CONSULTA_5 = """
SELECT a.nombre, ROUND(AVG(n.nota), 2) AS promedio
FROM alumnos a
JOIN notas n ON n.alumno_id = a.id
GROUP BY a.id, a.nombre
ORDER BY promedio DESC
"""

# ---------------------------------------------------------------------
# 6. Nombre de los alumnos con promedio mayor o igual a 7,
#    ordenados por nombre.                      (HAVING)
# ---------------------------------------------------------------------
CONSULTA_6 = """
SELECT a.nombre
FROM alumnos a
JOIN notas n ON n.alumno_id = a.id
GROUP BY a.id, a.nombre
HAVING AVG(n.nota) >= 7
ORDER BY a.nombre
"""

# ---------------------------------------------------------------------
# 7. Nombre de los alumnos que NO tienen ninguna nota cargada,
#    ordenados por nombre.                      (LEFT JOIN ... IS NULL  o  NOT IN)
# ---------------------------------------------------------------------
CONSULTA_7 = """
SELECT a.nombre
FROM alumnos a
LEFT JOIN notas n ON n.alumno_id = a.id
WHERE n.alumno_id IS NULL
ORDER BY a.nombre
"""

# ---------------------------------------------------------------------
# 8. Nota máxima y cantidad de aprobados (nota >= 4) por materia
#    (columnas: materia, maxima, aprobados), solo materias con notas,
#    ordenado por materia.                      (MAX + SUM/CASE o COUNT con condición)
# ---------------------------------------------------------------------
CONSULTA_8 = """
SELECT m.nombre AS materia,
       MAX(n.nota) AS maxima,
       SUM(CASE WHEN n.nota >= 4 THEN 1 ELSE 0 END) AS aprobados
FROM materias m
JOIN notas n ON n.materia_id = m.id
GROUP BY m.id, m.nombre
ORDER BY materia
"""

# ---------------------------------------------------------------------
# 9. Nombre de los alumnos (sin repetir) que tienen AL MENOS UNA nota
#    mayor al promedio general de todas las notas, ordenados por nombre.
#                                               (subconsulta + DISTINCT)
# ---------------------------------------------------------------------
CONSULTA_9 = """
SELECT DISTINCT a.nombre
FROM alumnos a
JOIN notas n ON n.alumno_id = a.id
WHERE n.nota > (SELECT AVG(nota) FROM notas)
ORDER BY a.nombre
"""

# ---------------------------------------------------------------------
# 10. INSERT: agregar la alumna "Julia", email "julia@unq.edu.ar",
#     carrera Informática (id 1), ingreso 2026.
# ---------------------------------------------------------------------
CONSULTA_10 = """
INSERT INTO alumnos (nombre, email, carrera_id, anio_ingreso)
VALUES ('Julia', 'julia@unq.edu.ar', 1, 2026)
"""

# ---------------------------------------------------------------------
# 11. UPDATE: sumarle 1 punto a todas las notas de la materia
#     "Bases de Datos" que sean menores a 10 (usá una subconsulta para
#     obtener el id de la materia por su nombre).
# ---------------------------------------------------------------------
CONSULTA_11 = """
UPDATE notas
SET nota = nota + 1
WHERE nota < 10
  AND materia_id = (SELECT id FROM materias WHERE nombre = 'Bases de Datos')
"""

# ---------------------------------------------------------------------
# 12. DELETE: borrar a los alumnos que no tienen ninguna nota.
# ---------------------------------------------------------------------
CONSULTA_12 = """
DELETE FROM alumnos
WHERE id NOT IN (SELECT alumno_id FROM notas)
"""


# =====================================================================
# DATOS Y TESTS (no hace falta tocar nada de acá para abajo)
# =====================================================================
DATOS = """
CREATE TABLE carreras (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE alumnos (
    id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, email TEXT UNIQUE,
    carrera_id INTEGER REFERENCES carreras(id), anio_ingreso INTEGER
);
CREATE TABLE materias (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE notas (
    alumno_id INTEGER REFERENCES alumnos(id), materia_id INTEGER REFERENCES materias(id),
    nota INTEGER CHECK (nota BETWEEN 1 AND 10)
);
INSERT INTO carreras VALUES (1, 'Informática'), (2, 'Música'), (3, 'Biotecnología'), (4, 'Educación');
INSERT INTO alumnos (nombre, email, carrera_id, anio_ingreso) VALUES
    ('Ana', 'ana@unq.edu.ar', 1, 2023),
    ('Luis', 'luis@unq.edu.ar', 2, 2024),
    ('Sofía', 'sofia@unq.edu.ar', 1, 2025),
    ('Pedro', 'pedro@unq.edu.ar', 1, 2022),
    ('Lucía', 'lucia@unq.edu.ar', 3, 2024),
    ('Martín', 'martin@unq.edu.ar', 2, 2025);
INSERT INTO materias VALUES (1, 'Programación'), (2, 'Bases de Datos'), (3, 'Armonía'), (4, 'Química');
INSERT INTO notas VALUES
    (1, 1, 8), (1, 2, 9), (2, 3, 7), (2, 1, 5), (3, 1, 10),
    (3, 2, 6), (4, 1, 3), (4, 2, 4), (5, 4, 9);
"""

ESPERADO = {
    1: [['Ana', 'ana@unq.edu.ar'], ['Lucía', 'lucia@unq.edu.ar'], ['Luis', 'luis@unq.edu.ar'], ['Martín', 'martin@unq.edu.ar'], ['Pedro', 'pedro@unq.edu.ar'], ['Sofía', 'sofia@unq.edu.ar']],
    2: [['Lucía'], ['Luis'], ['Martín'], ['Sofía']],
    3: [['Ana', 'Informática'], ['Lucía', 'Biotecnología'], ['Luis', 'Música'], ['Martín', 'Música'], ['Pedro', 'Informática'], ['Sofía', 'Informática']],
    4: [['Informática', 3], ['Música', 2], ['Biotecnología', 1], ['Educación', 0]],
    5: [['Lucía', 9.0], ['Ana', 8.5], ['Sofía', 8.0], ['Luis', 6.0], ['Pedro', 3.5]],
    6: [['Ana'], ['Lucía'], ['Sofía']],
    7: [['Martín']],
    8: [['Armonía', 7, 1], ['Bases de Datos', 9, 3], ['Programación', 10, 3], ['Química', 9, 1]],
    9: [['Ana'], ['Lucía'], ['Luis'], ['Sofía']],
    10: [['Ana', 'ana@unq.edu.ar', 1, 2023], ['Luis', 'luis@unq.edu.ar', 2, 2024], ['Sofía', 'sofia@unq.edu.ar', 1, 2025], ['Pedro', 'pedro@unq.edu.ar', 1, 2022], ['Lucía', 'lucia@unq.edu.ar', 3, 2024], ['Martín', 'martin@unq.edu.ar', 2, 2025], ['Julia', 'julia@unq.edu.ar', 1, 2026]],
    11: [[1, 1, 8], [1, 2, 10], [2, 1, 5], [2, 3, 7], [3, 1, 10], [3, 2, 7], [4, 1, 3], [4, 2, 5], [5, 4, 9]],
    12: [['Ana'], ['Luis'], ['Sofía'], ['Pedro'], ['Lucía']],
}


def base_nueva():
    conn = sqlite3.connect(":memory:")
    conn.executescript(DATOS)
    return conn


def pendiente(sql):
    lineas = [l for l in sql.strip().splitlines() if l.strip() and not l.strip().startswith("--")]
    return len(lineas) == 0


def probar(numero):
    sql = globals()[f"CONSULTA_{numero}"]
    nombre = f"Consulta {numero}"
    if pendiente(sql):
        print(f"  [PENDIENTE] {nombre}")
        return
    conn = base_nueva()
    try:
        if numero <= 9:
            obtenido = [list(f) for f in conn.execute(sql).fetchall()]
        else:
            conn.execute(sql)
            verificacion = {
                10: "SELECT nombre, email, carrera_id, anio_ingreso FROM alumnos ORDER BY id",
                11: "SELECT alumno_id, materia_id, nota FROM notas ORDER BY alumno_id, materia_id",
                12: "SELECT nombre FROM alumnos ORDER BY id",
            }[numero]
            obtenido = [list(f) for f in conn.execute(verificacion).fetchall()]
    except sqlite3.Error as e:
        print(f"  [ERROR]     {nombre}: error de SQL -> {e}")
        return
    if obtenido == ESPERADO[numero]:
        print(f"  [OK]        {nombre}")
    else:
        print(f"  [FALLA]     {nombre}")
        print(f"              esperaba: {ESPERADO[numero]}")
        print(f"              obtuve:   {obtenido}")


if __name__ == "__main__":
    print("Ejercicios de SQL")
    for i in range(1, 13):
        probar(i)
