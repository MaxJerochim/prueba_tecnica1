# =====================================================================
# EJERCICIOS 13 a 17 - PROGRAMACIÓN ORIENTADA A OBJETOS
# Completá cada método donde dice PENDIENTE y ejecutá:
#     python 03_objetos.py
# Podés agregar los atributos y métodos auxiliares que necesites.
# =====================================================================
import math
from abc import ABC, abstractmethod


# ---------------------------------------------------------------------
# EJERCICIO 13 - Cuenta bancaria
# - Una cuenta nueva tiene saldo 0.
# - depositar(monto): suma al saldo. Si monto <= 0 lanza ValueError.
# - extraer(monto): resta del saldo. Si monto <= 0 lanza ValueError.
#   Si no alcanza el saldo lanza RuntimeError("Saldo insuficiente").
# - saldo(): devuelve el saldo actual.
# ---------------------------------------------------------------------
class CuentaBancaria:
    def __init__(self, titular):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def depositar(self, monto):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def extraer(self, monto):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def saldo(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


# ---------------------------------------------------------------------
# EJERCICIO 14 - Producto y Carrito
# Producto tiene nombre y precio.
# Carrito:
# - agregar(producto, cantidad=1)
# - cantidad_items(): suma de todas las cantidades
# - total(): suma de precio * cantidad
# - total_con_descuento(porcentaje): total menos el porcentaje (ej: 10 -> 10% off)
#   Si el porcentaje no está entre 0 y 100 lanza ValueError.
# ---------------------------------------------------------------------
class Producto:
    def __init__(self, nombre, precio):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


class Carrito:
    def __init__(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def agregar(self, producto, cantidad=1):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def cantidad_items(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def total(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def total_con_descuento(self, porcentaje):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


# ---------------------------------------------------------------------
# EJERCICIO 15 - Herencia: Empleado y Gerente
# - Empleado(nombre, sueldo_base): sueldo() devuelve el sueldo base.
# - Gerente(nombre, sueldo_base, bono) HEREDA de Empleado:
#   sueldo() devuelve sueldo base + bono.
# - total_sueldos(empleados): suma los sueldos de una lista (polimorfismo).
# ---------------------------------------------------------------------
class Empleado:
    def __init__(self, nombre, sueldo_base):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def sueldo(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


class Gerente(Empleado):
    def __init__(self, nombre, sueldo_base, bono):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def sueldo(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


def total_sueldos(empleados):
    raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


# ---------------------------------------------------------------------
# EJERCICIO 16 - Ticket y MesaDeAyuda
# Ticket(titulo, prioridad):
# - prioridad debe ser 1, 2 o 3; si no, ValueError.
# - empieza en estado "abierto".
# - tomar(): "abierto" -> "en_curso". Si no estaba abierto, RuntimeError.
# - cerrar(): "en_curso" -> "cerrado". Si no estaba en curso, RuntimeError.
# MesaDeAyuda:
# - agregar(ticket)
# - abiertos(): lista de tickets en estado "abierto"
# - por_prioridad(): todos los tickets ordenados por prioridad (1 primero)
# ---------------------------------------------------------------------
class Ticket:
    def __init__(self, titulo, prioridad):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def tomar(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def cerrar(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


class MesaDeAyuda:
    def __init__(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def agregar(self, ticket):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def abiertos(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def por_prioridad(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


# ---------------------------------------------------------------------
# EJERCICIO 17 - Polimorfismo: figuras
# Figura es abstracta con el método area().
# - Circulo(radio): pi * radio^2
# - Rectangulo(base, altura): base * altura
# - Cuadrado(lado): HEREDA de Rectangulo (un cuadrado es un rectángulo de lado x lado)
# - area_total(figuras): suma de las áreas, redondeada a 2 decimales.
# ---------------------------------------------------------------------
class Figura(ABC):
    @abstractmethod
    def area(self):
        pass


class Circulo(Figura):
    def __init__(self, radio):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def area(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


class Rectangulo(Figura):
    def __init__(self, base, altura):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución

    def area(self):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


class Cuadrado(Rectangulo):
    def __init__(self, lado):
        raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


def area_total(figuras):
    raise NotImplementedError("PENDIENTE")  # borrá esta línea y escribí tu solución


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


def test_13():
    c = CuentaBancaria("Ana")
    igual(c.saldo(), 0)
    c.depositar(1000)
    c.extraer(300)
    igual(c.saldo(), 700)
    lanza(ValueError, lambda: c.depositar(0))
    lanza(ValueError, lambda: c.extraer(-5))
    lanza(RuntimeError, lambda: c.extraer(5000))
    igual(c.saldo(), 700)


def test_14():
    carrito = Carrito()
    igual(carrito.total(), 0)
    carrito.agregar(Producto("Mouse", 100), 2)
    carrito.agregar(Producto("Teclado", 300))
    igual(carrito.cantidad_items(), 3)
    igual(carrito.total(), 500)
    igual(carrito.total_con_descuento(10), 450)
    igual(carrito.total(), 500)
    lanza(ValueError, lambda: carrito.total_con_descuento(150))


def test_15():
    e = Empleado("Ana", 1000)
    g = Gerente("Luis", 2000, 500)
    igual(e.sueldo(), 1000)
    igual(g.sueldo(), 2500)
    igual(isinstance(g, Empleado), True)
    igual(total_sueldos([e, g]), 3500)
    igual(total_sueldos([]), 0)


def test_16():
    lanza(ValueError, lambda: Ticket("x", 5))
    t1 = Ticket("No anda el SIU", 1)
    t2 = Ticket("Cambiar mouse", 3)
    t3 = Ticket("Alta de usuario", 2)
    igual(t1.estado, "abierto")
    lanza(RuntimeError, t1.cerrar)
    t1.tomar()
    igual(t1.estado, "en_curso")
    lanza(RuntimeError, t1.tomar)
    t1.cerrar()
    igual(t1.estado, "cerrado")
    mesa = MesaDeAyuda()
    for t in (t2, t1, t3):
        mesa.agregar(t)
    igual([t.titulo for t in mesa.abiertos()], ["Cambiar mouse", "Alta de usuario"])
    igual([t.prioridad for t in mesa.por_prioridad()], [1, 2, 3])


def test_17():
    igual(round(Circulo(1).area(), 2), 3.14)
    igual(Rectangulo(2, 3).area(), 6)
    igual(Cuadrado(4).area(), 16)
    igual(isinstance(Cuadrado(1), Rectangulo), True)
    igual(area_total([Circulo(1), Rectangulo(2, 3), Cuadrado(2)]), 13.14)


if __name__ == "__main__":
    print("Programación orientada a objetos")
    probar("Ejercicio 13 - CuentaBancaria", test_13)
    probar("Ejercicio 14 - Producto y Carrito", test_14)
    probar("Ejercicio 15 - Empleado y Gerente", test_15)
    probar("Ejercicio 16 - Ticket y MesaDeAyuda", test_16)
    probar("Ejercicio 17 - Figuras", test_17)
