# =====================================================================
# SOLUCIÓN - EJERCICIOS 7 a 12 - LISTAS Y DICCIONARIOS
# Completá cada función donde dice PENDIENTE y ejecutá:
#     python 02_listas_y_diccionarios.py
# =====================================================================


# ---------------------------------------------------------------------
# EJERCICIO 7 - Aprobados ordenados
# Recibe alumnos ({"nombre", "nota"}) y devuelve una lista con los NOMBRES
# de los aprobados (nota >= 4), ordenados por nota de mayor a menor.
# Si dos tienen la misma nota, van en orden alfabético.
# Ejemplo: Ana 8, Luis 3, Sofía 9, Bruno 8 -> ["Sofía", "Ana", "Bruno"]
# ---------------------------------------------------------------------
def aprobados_ordenados(alumnos):
    aprobados = [a for a in alumnos if a["nota"] >= 4]
    aprobados.sort(key=lambda a: (-a["nota"], a["nombre"]))
    return [a["nombre"] for a in aprobados]


# ---------------------------------------------------------------------
# EJERCICIO 8 - Frecuencia de palabras
# Devuelve un diccionario palabra -> cantidad de veces que aparece.
# No distinguir mayúsculas de minúsculas (todo en minúscula).
# Ejemplo: "php js PHP" -> {"php": 2, "js": 1}
# ---------------------------------------------------------------------
def frecuencia_palabras(texto):
    conteo = {}
    for palabra in texto.lower().split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


# ---------------------------------------------------------------------
# EJERCICIO 9 - Agrupar por carrera
# Devuelve un diccionario carrera -> lista de nombres (en el orden original).
# Ejemplo: [{"nombre": "Ana", "carrera": "Info"}, {"nombre": "Luis", "carrera": "Música"}]
#          -> {"Info": ["Ana"], "Música": ["Luis"]}
# ---------------------------------------------------------------------
def agrupar_por_carrera(alumnos):
    grupos = {}
    for a in alumnos:
        if a["carrera"] not in grupos:
            grupos[a["carrera"]] = []
        grupos[a["carrera"]].append(a["nombre"])
    return grupos


# ---------------------------------------------------------------------
# EJERCICIO 10 - Sin duplicados
# Devuelve una lista nueva sin elementos repetidos, conservando el orden
# de la primera aparición.
# Ejemplo: [3, 1, 3, 2, 1] -> [3, 1, 2]
# ---------------------------------------------------------------------
def sin_duplicados(lista):
    vistos = set()
    resultado = []
    for x in lista:
        if x not in vistos:
            vistos.add(x)
            resultado.append(x)
    return resultado


# ---------------------------------------------------------------------
# EJERCICIO 11 - Buscar por legajo
# Devuelve el diccionario del alumno con ese legajo, o None si no existe.
# Ejemplo: buscar_por_legajo(alumnos, "A-2") -> {"legajo": "A-2", "nombre": "Luis"}
# ---------------------------------------------------------------------
def buscar_por_legajo(alumnos, legajo):
    for a in alumnos:
        if a["legajo"] == legajo:
            return a
    return None


# ---------------------------------------------------------------------
# EJERCICIO 12 - Total vendido por producto
# Recibe ventas ({"producto", "cantidad", "precio"}) y devuelve un diccionario
# producto -> total vendido (suma de cantidad * precio).
# Ejemplo: mouse 2 x 100, teclado 1 x 300, mouse 1 x 100 -> {"mouse": 300, "teclado": 300}
# ---------------------------------------------------------------------
def total_por_producto(ventas):
    totales = {}
    for v in ventas:
        totales[v["producto"]] = totales.get(v["producto"], 0) + v["cantidad"] * v["precio"]
    return totales


# =====================================================================
# TESTS (no hace falta tocar nada de acá para abajo)
# =====================================================================
def igual(actual, esperado):
    if actual != esperado:
        raise AssertionError(f"esperaba {esperado!r}, obtuve {actual!r}")


def probar(nombre, test):
    try:
        test()
        print(f"  [OK]        {nombre}")
    except NotImplementedError:
        print(f"  [PENDIENTE] {nombre}")
    except AssertionError as e:
        print(f"  [FALLA]     {nombre}: {e}")
    except Exception as e:
        print(f"  [ERROR]     {nombre}: {type(e).__name__}: {e}")


def test_7():
    alumnos = [
        {"nombre": "Ana", "nota": 8},
        {"nombre": "Luis", "nota": 3},
        {"nombre": "Sofía", "nota": 9},
        {"nombre": "Bruno", "nota": 8},
    ]
    igual(aprobados_ordenados(alumnos), ["Sofía", "Ana", "Bruno"])
    igual(aprobados_ordenados([{"nombre": "X", "nota": 1}]), [])


def test_8():
    igual(frecuencia_palabras("php js PHP"), {"php": 2, "js": 1})
    igual(frecuencia_palabras("hola"), {"hola": 1})
    igual(frecuencia_palabras(""), {})


def test_9():
    alumnos = [
        {"nombre": "Ana", "carrera": "Informática"},
        {"nombre": "Luis", "carrera": "Música"},
        {"nombre": "Sofía", "carrera": "Informática"},
    ]
    igual(agrupar_por_carrera(alumnos), {"Informática": ["Ana", "Sofía"], "Música": ["Luis"]})
    igual(agrupar_por_carrera([]), {})


def test_10():
    igual(sin_duplicados([3, 1, 3, 2, 1]), [3, 1, 2])
    igual(sin_duplicados(["a", "b", "a"]), ["a", "b"])
    igual(sin_duplicados([]), [])


def test_11():
    alumnos = [{"legajo": "A-1", "nombre": "Ana"}, {"legajo": "A-2", "nombre": "Luis"}]
    igual(buscar_por_legajo(alumnos, "A-2"), {"legajo": "A-2", "nombre": "Luis"})
    igual(buscar_por_legajo(alumnos, "Z-9"), None)


def test_12():
    ventas = [
        {"producto": "mouse", "cantidad": 2, "precio": 100},
        {"producto": "teclado", "cantidad": 1, "precio": 300},
        {"producto": "mouse", "cantidad": 1, "precio": 100},
    ]
    igual(total_por_producto(ventas), {"mouse": 300, "teclado": 300})
    igual(total_por_producto([]), {})


if __name__ == "__main__":
    print("Listas y diccionarios")
    probar("Ejercicio 7  - aprobados_ordenados", test_7)
    probar("Ejercicio 8  - frecuencia_palabras", test_8)
    probar("Ejercicio 9  - agrupar_por_carrera", test_9)
    probar("Ejercicio 10 - sin_duplicados", test_10)
    probar("Ejercicio 11 - buscar_por_legajo", test_11)
    probar("Ejercicio 12 - total_por_producto", test_12)
