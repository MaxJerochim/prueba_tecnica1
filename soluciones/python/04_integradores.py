# =====================================================================
# SOLUCIÓN - EJERCICIOS 18 a 20 - INTEGRADORES (estilo prueba técnica)
# Completá donde dice PENDIENTE y ejecutá:
#     python 04_integradores.py
# Podés agregar funciones, atributos y métodos auxiliares.
# =====================================================================
import json


# ---------------------------------------------------------------------
# EJERCICIO 18 - Validar un formulario de registro
# Recibe un diccionario con "nombre", "email", "edad" y "password".
# Devuelve un diccionario de errores {campo: mensaje}. Vacío si está todo bien.
# Reglas:
# - nombre: obligatorio (no vacío ni solo espacios)
# - email: debe contener "@" y un "." después del "@"
# - edad: número entero entre 18 y 99 (puede venir como texto: "25")
# - password: al menos 8 caracteres y al menos un número
# Si falta un campo, cuenta como error de ese campo.
# ---------------------------------------------------------------------
def validar_registro(datos):
    errores = {}

    nombre = str(datos.get("nombre", "")).strip()
    if nombre == "":
        errores["nombre"] = "El nombre es obligatorio"

    email = str(datos.get("email", ""))
    arroba = email.find("@")
    if arroba <= 0 or "." not in email[arroba:]:
        errores["email"] = "Email inválido"

    try:
        edad = int(datos.get("edad"))
        if edad < 18 or edad > 99:
            errores["edad"] = "La edad debe estar entre 18 y 99"
    except (TypeError, ValueError):
        errores["edad"] = "La edad debe ser un número"

    password = str(datos.get("password", ""))
    if len(password) < 8 or not any(c.isdigit() for c in password):
        errores["password"] = "Mínimo 8 caracteres y al menos un número"

    return errores


# ---------------------------------------------------------------------
# EJERCICIO 19 - Resumen de pedidos (JSON)
# Recibe un TEXTO JSON con una lista de pedidos:
#   [{"cliente": "Ana", "items": [{"producto": "mouse", "precio": 100, "cantidad": 2}, ...]}, ...]
# Devuelve un diccionario:
#   {"cantidad_pedidos": int,
#    "total_general": suma de todos los precio * cantidad,
#    "cliente_top": el cliente que más gastó en total (sumando todos sus pedidos),
#                   o None si no hay pedidos}
# ---------------------------------------------------------------------
def resumen_pedidos(texto_json):
    pedidos = json.loads(texto_json)
    total_general = 0
    gasto_por_cliente = {}
    for pedido in pedidos:
        total_pedido = 0
        for item in pedido["items"]:
            total_pedido += item["precio"] * item["cantidad"]
        total_general += total_pedido
        cliente = pedido["cliente"]
        gasto_por_cliente[cliente] = gasto_por_cliente.get(cliente, 0) + total_pedido

    cliente_top = None
    for cliente, gasto in gasto_por_cliente.items():
        if cliente_top is None or gasto > gasto_por_cliente[cliente_top]:
            cliente_top = cliente

    return {
        "cantidad_pedidos": len(pedidos),
        "total_general": total_general,
        "cliente_top": cliente_top,
    }


# ---------------------------------------------------------------------
# EJERCICIO 20 - Mini biblioteca
# - agregar_libro(isbn, titulo)
# - registrar_socio(socio_id, nombre)
# - prestar(isbn, socio_id): presta el libro al socio. Lanza ValueError si:
#     el libro no existe, el socio no existe, el libro ya está prestado,
#     o el socio ya tiene 3 libros prestados (máximo 3).
# - devolver(isbn): el libro vuelve a estar disponible.
#     Lanza ValueError si el libro no estaba prestado.
# - disponibles(): lista de TÍTULOS disponibles, en orden alfabético.
# - prestamos_de(socio_id): lista de TÍTULOS que tiene el socio, en orden alfabético.
# ---------------------------------------------------------------------
class Biblioteca:
    MAXIMO_PRESTAMOS = 3

    def __init__(self):
        self._libros = {}      # isbn -> titulo
        self._socios = {}      # socio_id -> nombre
        self._prestamos = {}   # isbn -> socio_id

    def agregar_libro(self, isbn, titulo):
        self._libros[isbn] = titulo

    def registrar_socio(self, socio_id, nombre):
        self._socios[socio_id] = nombre

    def prestar(self, isbn, socio_id):
        if isbn not in self._libros:
            raise ValueError("El libro no existe")
        if socio_id not in self._socios:
            raise ValueError("El socio no existe")
        if isbn in self._prestamos:
            raise ValueError("El libro ya está prestado")
        cantidad = list(self._prestamos.values()).count(socio_id)
        if cantidad >= self.MAXIMO_PRESTAMOS:
            raise ValueError("El socio alcanzó el máximo de préstamos")
        self._prestamos[isbn] = socio_id

    def devolver(self, isbn):
        if isbn not in self._prestamos:
            raise ValueError("El libro no estaba prestado")
        del self._prestamos[isbn]

    def disponibles(self):
        return sorted(t for isbn, t in self._libros.items() if isbn not in self._prestamos)

    def prestamos_de(self, socio_id):
        return sorted(self._libros[isbn] for isbn, s in self._prestamos.items() if s == socio_id)


# =====================================================================
# TESTS (no hace falta tocar nada de acá para abajo)
# =====================================================================
def igual(actual, esperado):
    if actual != esperado:
        raise AssertionError(f"esperaba {esperado!r}, obtuve {actual!r}")


def lanza(tipo, funcion):
    try:
        funcion()
    except NotImplementedError:
        raise
    except tipo:
        return
    except Exception as e:
        raise AssertionError(f"esperaba {tipo.__name__}, lanzó {type(e).__name__}")
    raise AssertionError(f"esperaba que lance {tipo.__name__} y no lanzó nada")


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


def test_18():
    ok = {"nombre": "Ana", "email": "ana@unq.edu.ar", "edad": "25", "password": "clave1234"}
    igual(validar_registro(ok), {})
    malo = {"nombre": "  ", "email": "ana.unq", "edad": "15", "password": "corta"}
    igual(sorted(validar_registro(malo).keys()), ["edad", "email", "nombre", "password"])
    igual(sorted(validar_registro({}).keys()), ["edad", "email", "nombre", "password"])
    igual(list(validar_registro({**ok, "edad": "veinte"}).keys()), ["edad"])
    igual(list(validar_registro({**ok, "password": "sinnumeros"}).keys()), ["password"])
    igual(list(validar_registro({**ok, "email": "ana@unq"}).keys()), ["email"])


def test_19():
    pedidos = json.dumps([
        {"cliente": "Ana", "items": [{"producto": "mouse", "precio": 100, "cantidad": 2}]},
        {"cliente": "Luis", "items": [{"producto": "monitor", "precio": 500, "cantidad": 1},
                                      {"producto": "cable", "precio": 50, "cantidad": 2}]},
        {"cliente": "Ana", "items": [{"producto": "teclado", "precio": 300, "cantidad": 1}]},
    ])
    igual(resumen_pedidos(pedidos), {"cantidad_pedidos": 3, "total_general": 1100, "cliente_top": "Luis"})
    igual(resumen_pedidos("[]"), {"cantidad_pedidos": 0, "total_general": 0, "cliente_top": None})


def test_20():
    b = Biblioteca()
    b.agregar_libro("111", "Rayuela")
    b.agregar_libro("222", "Ficciones")
    b.agregar_libro("333", "El Aleph")
    b.agregar_libro("444", "Martín Fierro")
    b.registrar_socio(1, "Ana")
    igual(b.disponibles(), ["El Aleph", "Ficciones", "Martín Fierro", "Rayuela"])
    b.prestar("111", 1)
    b.prestar("222", 1)
    igual(b.disponibles(), ["El Aleph", "Martín Fierro"])
    igual(b.prestamos_de(1), ["Ficciones", "Rayuela"])
    lanza(ValueError, lambda: b.prestar("111", 1))      # ya prestado
    lanza(ValueError, lambda: b.prestar("999", 1))      # libro inexistente
    lanza(ValueError, lambda: b.prestar("333", 99))     # socio inexistente
    b.prestar("333", 1)
    lanza(ValueError, lambda: b.prestar("444", 1))      # máximo 3
    b.devolver("111")
    igual(b.prestamos_de(1), ["El Aleph", "Ficciones"])
    lanza(ValueError, lambda: b.devolver("111"))        # no estaba prestado
    b.prestar("444", 1)
    igual(b.disponibles(), ["Rayuela"])


if __name__ == "__main__":
    print("Integradores")
    probar("Ejercicio 18 - validar_registro", test_18)
    probar("Ejercicio 19 - resumen_pedidos", test_19)
    probar("Ejercicio 20 - Biblioteca", test_20)
