# =====================================================================
# SOLUCIÓN - ENCONTRÁ EL ERROR
# Cada corrección explica el error y cómo detectarlo.
# Ejecutar:  python 05_encontra_el_error.py
# =====================================================================
import sqlite3


# BUG 1 - range(1, ...) arranca en el índice 1: se saltea el PRIMER elemento.
# Error "off by one". Corrección: recorrer los valores directamente.
def sumar_todos(numeros):
    total = 0
    for n in numeros:
        total += n
    return total


# BUG 2 - ">" excluye el 18. Error en el valor límite: usar ">=".
# Siempre probar los bordes: 17, 18 y 19.
def es_mayor_de_edad(edad):
    return edad >= 18


# BUG 3 - El "else: return None" corta el for en la PRIMERA vuelta:
# solo revisa el primer alumno. El "no lo encontré" va DESPUÉS del for.
def buscar_por_legajo(alumnos, legajo):
    for a in alumnos:
        if a["legajo"] == legajo:
            return a
    return None


# BUG 4 - El valor por defecto [] se crea UNA sola vez y se comparte
# entre llamadas (trampa clásica de Python). Usar None.
def agregar_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


# BUG 5 - "==" compara (y descarta el resultado); para asignar es "=".
class Ticket:
    def __init__(self, titulo):
        self.titulo = titulo
        self.estado = "abierto"

    def cerrar(self):
        self.estado = "cerrado"


# BUG 6 - Inyección SQL: el texto del usuario se mete dentro del SQL.
# Con  ' OR '1'='1  la consulta queda  WHERE usuario = '' OR '1'='1'  y trae TODO.
# Corrección: consulta parametrizada (el dato viaja separado del SQL).
def buscar_usuario(conn, usuario):
    return conn.execute("SELECT nombre FROM usuarios WHERE usuario = ?", (usuario,)).fetchall()


# =====================================================================
# TESTS
# =====================================================================
def igual(actual, esperado):
    if actual != esperado:
        raise AssertionError(f"esperaba {esperado!r}, obtuve {actual!r}")


def probar(nombre, test):
    try:
        test()
        print(f"  [OK]    {nombre}")
    except AssertionError as e:
        print(f"  [FALLA] {nombre}: {e}")
    except Exception as e:
        print(f"  [ERROR] {nombre}: {type(e).__name__}: {e}")


def test_1():
    igual(sumar_todos([5, 1, 2]), 8)
    igual(sumar_todos([]), 0)


def test_2():
    igual(es_mayor_de_edad(18), True)
    igual(es_mayor_de_edad(17), False)


def test_3():
    alumnos = [{"legajo": "A-1"}, {"legajo": "A-2"}]
    igual(buscar_por_legajo(alumnos, "A-2"), {"legajo": "A-2"})
    igual(buscar_por_legajo(alumnos, "Z"), None)


def test_4():
    igual(agregar_tag("php"), ["php"])
    igual(agregar_tag("js"), ["js"])


def test_5():
    t = Ticket("Wifi")
    t.cerrar()
    igual(t.estado, "cerrado")


def test_6():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (usuario TEXT, nombre TEXT)")
    conn.executemany("INSERT INTO usuarios VALUES (?, ?)", [("ana", "Ana"), ("luis", "Luis")])
    igual(buscar_usuario(conn, "ana"), [("Ana",)])
    igual(buscar_usuario(conn, "' OR '1'='1"), [])


if __name__ == "__main__":
    print("Encontrá el error (solución)")
    probar("Bug 1 - sumar_todos", test_1)
    probar("Bug 2 - es_mayor_de_edad", test_2)
    probar("Bug 3 - buscar_por_legajo", test_3)
    probar("Bug 4 - agregar_tag", test_4)
    probar("Bug 5 - Ticket.cerrar", test_5)
    probar("Bug 6 - buscar_usuario", test_6)
