# =====================================================================
# ENCONTRÁ EL ERROR (6 bugs)
# Cada función tiene UN error. Para cada una:
#   1) Leé el código y explicá en voz alta qué hace.
#   2) Encontrá el error SIN ejecutar.
#   3) Corregilo y ejecutá:  python 05_encontra_el_error.py
# Esto simula la parte de "mantenimiento": entender código ajeno.
# =====================================================================
import sqlite3


# BUG 1 - Debería sumar TODOS los números de la lista.
def sumar_todos(numeros):
    total = 0
    for i in range(1, len(numeros)):
        total += numeros[i]
    return total


# BUG 2 - Una persona es mayor de edad desde los 18 años inclusive.
def es_mayor_de_edad(edad):
    return edad > 18


# BUG 3 - Debería buscar en TODA la lista y devolver None solo si no lo encuentra.
def buscar_por_legajo(alumnos, legajo):
    for a in alumnos:
        if a["legajo"] == legajo:
            return a
        else:
            return None


# BUG 4 - Cada llamada sin lista debería empezar con una lista NUEVA.
def agregar_tag(tag, tags=[]):
    tags.append(tag)
    return tags


# BUG 5 - cerrar() debería dejar el ticket en estado "cerrado".
class Ticket:
    def __init__(self, titulo):
        self.titulo = titulo
        self.estado = "abierto"

    def cerrar(self):
        self.estado == "cerrado"


# BUG 6 - Funciona, pero tiene un problema GRAVE de seguridad. (Pista: probá con  ' OR '1'='1 )
def buscar_usuario(conn, usuario):
    consulta = f"SELECT nombre FROM usuarios WHERE usuario = '{usuario}'"
    return conn.execute(consulta).fetchall()


# =====================================================================
# TESTS (no hace falta tocar nada de acá para abajo)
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
    print("Encontrá el error")
    probar("Bug 1 - sumar_todos", test_1)
    probar("Bug 2 - es_mayor_de_edad", test_2)
    probar("Bug 3 - buscar_por_legajo", test_3)
    probar("Bug 4 - agregar_tag", test_4)
    probar("Bug 5 - Ticket.cerrar", test_5)
    probar("Bug 6 - buscar_usuario", test_6)
