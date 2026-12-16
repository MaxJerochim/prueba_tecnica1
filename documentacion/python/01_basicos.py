# =====================================================================
# 01 - BÁSICOS DE PYTHON
# Variables y tipos, strings, condicionales, iteración y listas.
# En Python la INDENTACIÓN define los bloques (no hay llaves ni ;).
# Ejecutar:  python 01_basicos.py
# =====================================================================

# ---------------------------------------------------------------------
# 1. VARIABLES Y TIPOS
# ---------------------------------------------------------------------
entero = 42              # int
decimal = 3.14           # float
texto = "Hola"           # str
booleano = True          # bool (con mayúscula)
nada = None              # None (equivale a null)

print(type(entero), type(decimal), type(texto), type(booleano), type(nada))

# Type hints (opcionales, documentan el tipo; no se validan al ejecutar)
edad: int = 22
nombre: str = "Ana"

# Constantes: por convención en MAYÚSCULAS (Python no las protege)
IVA = 0.21

# Conversión
print(int("25"), float("19.99"), str(100), bool(0), bool("x"))
print(int(7.9))                  # 7 (trunca)

# Comparación: == compara valor; "is" compara identidad (usar "is" solo con None)
print(0 == 0.0, nada is None)

# Valores "falsy": False, 0, 0.0, "", [], {}, set(), None
if not []:
    print("lista vacía es falsy")

# Valor por defecto
usuario = None
print(usuario or "invitado")

# División
print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)   # 3.5  3 (entera)  1 (resto)  1024

# ---------------------------------------------------------------------
# 2. STRINGS
# ---------------------------------------------------------------------
nombre = "Ana"
print("Hola " + nombre)                  # concatenar
print(f"Hola {nombre}, 2+2={2 + 2}")     # f-string (la forma recomendada)
print(f"Promedio: {7.456:.2f}")          # formato con 2 decimales
print(f"{42:05d}")                       # 00042

frase = "  Universidad Nacional de Quilmes  "
print(len(frase))
print(frase.strip())                     # quita espacios
print(frase.upper(), frase.lower())
print(frase.replace("Quilmes", "UNQ"))
print("Programador"[0:8])                # slicing -> Programa
print("Programador"[-3:])                # últimos 3 -> dor
print("Hola mundo".find("mundo"))        # 5 (o -1)
print("mundo" in "Hola mundo")           # True
print("Hola".startswith("Ho"), "Hola".endswith("la"))
print("ab" * 3)                          # ababab

partes = "php,js,python".split(",")      # str -> lista
print(" | ".join(partes))                # lista -> str

# Los strings son INMUTABLES: los métodos devuelven uno nuevo
s = "hola"
s.upper()
print(s)          # sigue "hola"

# String multilínea
sql = """
SELECT *
FROM alumnos
"""

# ---------------------------------------------------------------------
# 3. CONDICIONALES
# ---------------------------------------------------------------------
nota = 7
if nota >= 7:
    print("Promocionado")
elif nota >= 4:
    print("Aprobado")
else:
    print("Desaprobado")

# and, or, not (en palabras)
if nota >= 4 and nota <= 10:
    print("Nota válida")
if 4 <= nota <= 10:              # comparación encadenada (propio de Python)
    print("Igual pero más pythónico")

# Ternario
estado = "aprobado" if nota >= 4 else "desaprobado"
print(estado)

# match (Python 3.10+), parecido a switch
prioridad = 2
match prioridad:
    case 1:
        print("alta")
    case 2:
        print("media")
    case _:
        print("baja")

# Diccionario como tabla
etiquetas = {1: "alta", 2: "media", 3: "baja"}
print(etiquetas.get(prioridad, "desconocida"))

# ---------------------------------------------------------------------
# 4. ITERACIÓN
# ---------------------------------------------------------------------
for i in range(3):               # 0, 1, 2
    print("for:", i)

for i in range(2, 10, 3):        # inicio, fin (excluido), paso -> 2, 5, 8
    print("range:", i)

contador = 0
while contador < 3:
    print("while:", contador)
    contador += 1                # no existe ++ en Python

lenguajes = ["php", "js", "python"]
for lenguaje in lenguajes:
    print("for:", lenguaje)

for i, lenguaje in enumerate(lenguajes):      # con índice
    print(i, lenguaje)

alumno = {"nombre": "Ana", "nota": 8}
for clave, valor in alumno.items():           # diccionario
    print(f"{clave}: {valor}")

for nombre_, nota_ in zip(["Ana", "Luis"], [8, 3]):   # recorrer dos listas juntas
    print(nombre_, nota_)

for i in range(10):
    if i % 2 == 0:
        continue
    if i > 7:
        break
    print("impar:", i)

# ---------------------------------------------------------------------
# 5. LISTAS (los "arrays" de Python)
# ---------------------------------------------------------------------
numeros = [5, 3, 8, 1]
numeros.append(10)               # al final
numeros.insert(0, 0)             # en una posición
print(numeros.pop())             # saca el último
print(numeros.pop(0))            # saca el de índice 0
print(numeros, len(numeros), numeros[0], numeros[-1])

# Slicing [inicio:fin:paso]
print(numeros[1:3], numeros[::-1])   # sublista, invertida

# Búsqueda
print(8 in numeros, numeros.index(8), numeros.count(8))

# Lista de diccionarios (lo que devuelve una consulta o una API)
alumnos = [
    {"nombre": "Ana", "nota": 8},
    {"nombre": "Luis", "nota": 3},
    {"nombre": "Sofía", "nota": 9},
]

# List comprehensions (MUY usadas en Python): [expresión for x in lista if condición]
dobles = [n * 2 for n in [1, 2, 3]]
aprobados = [a for a in alumnos if a["nota"] >= 4]
nombres = [a["nombre"] for a in alumnos]
total = sum(a["nota"] for a in alumnos)
print(dobles, aprobados, nombres, total)

# map / filter (menos usados que las comprehensions)
print(list(map(lambda n: n * 2, [1, 2, 3])))
print(list(filter(lambda a: a["nota"] >= 4, alumnos)))

print(any(a["nota"] < 4 for a in alumnos), all(a["nota"] >= 1 for a in alumnos))
print(max(numeros), min(numeros), sum(numeros))
print(max(alumnos, key=lambda a: a["nota"])["nombre"])   # alumno con mejor nota

# Ordenar
print(sorted([10, 9, 1]))                                  # devuelve lista NUEVA
print(sorted(alumnos, key=lambda a: a["nota"], reverse=True))
numeros.sort()                                             # ordena la MISMA lista
print(numeros)

# Otras
print([1, 2] + [3, 4], [0] * 3)
print(list(set([1, 1, 2, 3, 3])))       # únicos
copia = numeros.copy()                  # copia (numeros2 = numeros NO copia)

# Desempaquetado
primero, segundo, *resto = [10, 20, 30, 40]
print(primero, segundo, resto)
a, b = 1, 2
a, b = b, a                             # intercambio sin variable auxiliar
print(a, b)

# Tuplas: como listas pero INMUTABLES
punto = (3, 4)
x, y = punto
print(x, y)
