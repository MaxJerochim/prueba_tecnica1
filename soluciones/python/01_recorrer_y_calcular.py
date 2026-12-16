# =====================================================================
# SOLUCIÓN - EJERCICIOS 1 a 6 - RECORRER Y CALCULAR
# Completá cada función donde dice PENDIENTE y ejecutá:
#     python 01_recorrer_y_calcular.py
# Al final se corren los tests: OK / FALLA / PENDIENTE.
# =====================================================================


# ---------------------------------------------------------------------
# EJERCICIO 1 - Promedio de aprobados
# Recibe una lista de alumnos (diccionarios con "nombre", "carrera", "nota")
# y una carrera. Devuelve el promedio de notas de los APROBADOS (nota >= 4)
# de esa carrera. Si no hay ninguno, devuelve 0.
# Ejemplo: Ana 8, Sofía 9, Pedro 3 (Informática) -> 8.5
# ---------------------------------------------------------------------
def promedio_aprobados(alumnos, carrera):
    notas = []
    for a in alumnos:
        if a["carrera"] == carrera and a["nota"] >= 4:
            notas.append(a["nota"])
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


# ---------------------------------------------------------------------
# EJERCICIO 2 - Mayor y menor
# Devuelve una tupla (mayor, menor) de una lista de números
# SIN usar max() ni min(). Si la lista está vacía, devuelve None.
# Ejemplo: [4, 9, 1, 7] -> (9, 1)
# ---------------------------------------------------------------------
def mayor_y_menor(numeros):
    if len(numeros) == 0:
        return None
    mayor = numeros[0]
    menor = numeros[0]
    for n in numeros:
        if n > mayor:
            mayor = n
        if n < menor:
            menor = n
    return (mayor, menor)


# ---------------------------------------------------------------------
# EJERCICIO 3 - Contar vocales y palabras
# a) contar_vocales: cuántas vocales tiene el texto (mayúsculas y minúsculas,
#    con o sin acento: a e i o u á é í ó ú).
# b) contar_palabras: cuántas palabras tiene (puede haber espacios de más).
# Ejemplo: "Hola  mundo" -> 4 vocales, 2 palabras
# ---------------------------------------------------------------------
def contar_vocales(texto):
    cantidad = 0
    for letra in texto.lower():
        if letra in "aeiouáéíóú":
            cantidad += 1
    return cantidad


def contar_palabras(texto):
    return len(texto.split())


# ---------------------------------------------------------------------
# EJERCICIO 4 - Palíndromo
# Devuelve True si el texto se lee igual al derecho y al revés,
# ignorando mayúsculas y espacios.
# Ejemplo: "Anita lava la tina" -> True,  "Hola" -> False
# ---------------------------------------------------------------------
def es_palindromo(texto):
    limpio = texto.lower().replace(" ", "")
    return limpio == limpio[::-1]


# ---------------------------------------------------------------------
# EJERCICIO 5 - FizzBuzz
# Devuelve una lista con los números del 1 al n como texto, pero:
# múltiplos de 3 -> "Fizz", de 5 -> "Buzz", de 3 y 5 -> "FizzBuzz".
# Ejemplo: fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]
# ---------------------------------------------------------------------
def fizzbuzz(n):
    resultado = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            resultado.append("FizzBuzz")
        elif i % 3 == 0:
            resultado.append("Fizz")
        elif i % 5 == 0:
            resultado.append("Buzz")
        else:
            resultado.append(str(i))
    return resultado


# ---------------------------------------------------------------------
# EJERCICIO 6 - Suma de pares
# Devuelve la suma de los números pares de la lista.
# Ejemplo: [1, 2, 3, 4, 10] -> 16
# ---------------------------------------------------------------------
def suma_pares(numeros):
    total = 0
    for n in numeros:
        if n % 2 == 0:
            total += n
    return total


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


def test_1():
    alumnos = [
        {"nombre": "Ana", "carrera": "Informática", "nota": 8},
        {"nombre": "Luis", "carrera": "Música", "nota": 5},
        {"nombre": "Sofía", "carrera": "Informática", "nota": 9},
        {"nombre": "Pedro", "carrera": "Informática", "nota": 3},
    ]
    igual(promedio_aprobados(alumnos, "Informática"), 8.5)
    igual(promedio_aprobados(alumnos, "Música"), 5)
    igual(promedio_aprobados(alumnos, "Medicina"), 0)
    igual(promedio_aprobados([], "Informática"), 0)


def test_2():
    igual(mayor_y_menor([4, 9, 1, 7]), (9, 1))
    igual(mayor_y_menor([-3, -8, -1]), (-1, -8))
    igual(mayor_y_menor([5]), (5, 5))
    igual(mayor_y_menor([]), None)


def test_3():
    igual(contar_vocales("Hola  mundo"), 4)
    igual(contar_vocales("UNIVERSIDAD"), 5)
    igual(contar_vocales("canción"), 3)
    igual(contar_vocales("xyz"), 0)
    igual(contar_palabras("Hola  mundo"), 2)
    igual(contar_palabras("  Universidad Nacional de Quilmes "), 4)
    igual(contar_palabras(""), 0)


def test_4():
    igual(es_palindromo("Anita lava la tina"), True)
    igual(es_palindromo("reconocer"), True)
    igual(es_palindromo("Hola"), False)


def test_5():
    igual(fizzbuzz(5), ["1", "2", "Fizz", "4", "Buzz"])
    igual(fizzbuzz(15)[-1], "FizzBuzz")
    igual(len(fizzbuzz(30)), 30)


def test_6():
    igual(suma_pares([1, 2, 3, 4, 10]), 16)
    igual(suma_pares([1, 3, 5]), 0)
    igual(suma_pares([]), 0)
    igual(suma_pares([-2, 2]), 0)


if __name__ == "__main__":
    print("Recorrer y calcular")
    probar("Ejercicio 1 - promedio_aprobados", test_1)
    probar("Ejercicio 2 - mayor_y_menor", test_2)
    probar("Ejercicio 3 - contar_vocales / contar_palabras", test_3)
    probar("Ejercicio 4 - es_palindromo", test_4)
    probar("Ejercicio 5 - fizzbuzz", test_5)
    probar("Ejercicio 6 - suma_pares", test_6)
