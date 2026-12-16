# =====================================================================
# 03 - FUNCIONES EN PYTHON
# Ejecutar:  python 03_funciones.py
# =====================================================================
from functools import reduce


# ---------------------------------------------------------------------
# 1. Función básica con type hints
# ---------------------------------------------------------------------
def sumar(a: int, b: int) -> int:
    """Docstring: describe qué hace la función."""
    return a + b


print(sumar(2, 3))


# ---------------------------------------------------------------------
# 2. Parámetros por defecto y argumentos con nombre
# ---------------------------------------------------------------------
def saludar(nombre: str = "invitado", titulo: str | None = None) -> str:
    return f"Hola {titulo} {nombre}" if titulo else f"Hola {nombre}"


print(saludar(), saludar("Pérez", "Dr."), saludar(titulo="Lic.", nombre="Gómez"))

# ¡TRAMPA CLÁSICA! No usar listas/dicts como valor por defecto
def agregar_mal(item, lista=[]):        # la lista se comparte entre llamadas
    lista.append(item)
    return lista


def agregar_bien(item, lista=None):
    if lista is None:
        lista = []
    lista.append(item)
    return lista


print(agregar_mal(1), agregar_mal(2))     # [1, 2] [1, 2]  <- bug
print(agregar_bien(1), agregar_bien(2))   # [1] [2]


# ---------------------------------------------------------------------
# 3. *args y **kwargs (cantidad variable de argumentos)
# ---------------------------------------------------------------------
def promedio(*numeros: float) -> float:
    return sum(numeros) / len(numeros) if numeros else 0


def crear_ticket(titulo: str, **extras) -> dict:
    return {"titulo": titulo, **extras}


print(promedio(8, 9, 10), promedio(*[4, 6]))
print(crear_ticket("Wifi", prioridad=1, area="Sistemas"))
datos = {"titulo": "SIU", "prioridad": 2}
print(crear_ticket(**datos))              # desempaquetar dict


# ---------------------------------------------------------------------
# 4. Mutables vs inmutables
# ---------------------------------------------------------------------
def cambiar(n: int, lista: list) -> None:
    n = 100              # int es inmutable: no afecta afuera
    lista.append(100)    # list es mutable: se modifica el original


num, lst = 1, [1]
cambiar(num, lst)
print(num, lst)          # 1 [1, 100]


# ---------------------------------------------------------------------
# 5. Devolver varios valores (en realidad, una tupla)
# ---------------------------------------------------------------------
def min_max(nums: list[int]) -> tuple[int, int]:
    return min(nums), max(nums)


menor, mayor = min_max([4, 9, 1])
print(menor, mayor)

# ---------------------------------------------------------------------
# 6. lambda, funciones como parámetro, closures
# ---------------------------------------------------------------------
cuadrado = lambda n: n * n     # función anónima de una línea
print(cuadrado(4))


def aplicar_a_todos(lista, f):
    return [f(x) for x in lista]


print(aplicar_a_todos([1, 2, 3], cuadrado), aplicar_a_todos(["ana"], str.upper))


def crear_multiplicador(factor):
    def multiplicar(n):
        return n * factor      # closure: recuerda factor
    return multiplicar


triple = crear_multiplicador(3)
print(triple(5))


def crear_contador():
    cuenta = 0
    def incrementar():
        nonlocal cuenta        # para modificar la variable de afuera
        cuenta += 1
        return cuenta
    return incrementar


c = crear_contador()
c(); c()
print(c())   # 3

print(reduce(lambda acc, x: acc + x, [1, 2, 3], 0))


# ---------------------------------------------------------------------
# 7. Decoradores (funciones que envuelven funciones; Flask los usa: @app.get)
# ---------------------------------------------------------------------
def loguear(f):
    def envoltura(*args, **kwargs):
        print(f"-> llamando a {f.__name__}{args}")
        return f(*args, **kwargs)
    return envoltura


@loguear
def restar(a, b):
    return a - b


print(restar(10, 4))


# ---------------------------------------------------------------------
# 8. Recursión
# ---------------------------------------------------------------------
def factorial(n: int) -> int:
    return 1 if n <= 1 else n * factorial(n - 1)


def fibonacci(n: int) -> int:
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


print(factorial(5), fibonacci(10))


# ---------------------------------------------------------------------
# 9. Generadores (yield): producen valores de a uno, sin armar toda la lista
# ---------------------------------------------------------------------
def pares_hasta(n):
    for i in range(0, n + 1, 2):
        yield i


print(list(pares_hasta(10)))


# ---------------------------------------------------------------------
# 10. Ejemplo integrador: promedio de aprobados
# ---------------------------------------------------------------------
def promedio_aprobados(alumnos: list[dict], carrera: str) -> float:
    notas = [a["nota"] for a in alumnos if a["carrera"] == carrera and a["nota"] >= 4]
    return sum(notas) / len(notas) if notas else 0


alumnos = [
    {"nombre": "Ana", "carrera": "Informática", "nota": 8},
    {"nombre": "Luis", "carrera": "Música", "nota": 5},
    {"nombre": "Sofía", "carrera": "Informática", "nota": 9},
    {"nombre": "Pedro", "carrera": "Informática", "nota": 3},
]
print(promedio_aprobados(alumnos, "Informática"), promedio_aprobados(alumnos, "Medicina"))


# ---------------------------------------------------------------------
# 11. Punto de entrada: el código acá adentro solo corre si se ejecuta
#     el archivo directamente (no si se importa desde otro módulo)
# ---------------------------------------------------------------------
if __name__ == "__main__":
    print("Ejecutado directamente")
