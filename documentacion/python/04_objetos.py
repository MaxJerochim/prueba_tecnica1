# =====================================================================
# 04 - PROGRAMACIÓN ORIENTADA A OBJETOS EN PYTHON
# Clases, encapsulamiento, @property, herencia, clases abstractas (ABC),
# polimorfismo, métodos de clase/estáticos, Enum, dataclass, métodos mágicos.
# Ejecutar:  python 04_objetos.py
# =====================================================================
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
import copy
import math


# ---------------------------------------------------------------------
# 1. CLASE + ENCAPSULAMIENTO
# ---------------------------------------------------------------------
# Python no tiene private real. Convención:
#   _atributo  -> "privado" (no tocar desde afuera)
#   __atributo -> name mangling (más difícil de acceder)
class CuentaBancaria:
    def __init__(self, titular: str):       # constructor
        self.titular = titular              # self = this
        self._saldo = 0.0

    def depositar(self, monto: float) -> None:
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        self._saldo += monto

    def extraer(self, monto: float) -> None:
        if monto > self._saldo:
            raise RuntimeError("Saldo insuficiente")
        self._saldo -= monto

    @property                               # getter: se usa como atributo
    def saldo(self) -> float:
        return self._saldo


cuenta = CuentaBancaria("Ana")
cuenta.depositar(1000)
cuenta.extraer(300)
print(f"{cuenta.titular}: {cuenta.saldo}")   # Ana: 700.0
# cuenta.saldo = 5   -> AttributeError (no tiene setter)


# ---------------------------------------------------------------------
# 2. HERENCIA + super()
# ---------------------------------------------------------------------
class Persona:
    def __init__(self, nombre: str, edad: int):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self) -> str:
        return f"Soy {self.nombre} y tengo {self.edad} años"


class Alumno(Persona):
    def __init__(self, nombre: str, edad: int, legajo: str):
        super().__init__(nombre, edad)
        self._legajo = legajo

    def presentarse(self) -> str:             # override
        return f"{super().presentarse()}, legajo {self._legajo}"


alumno = Alumno("Luis", 22, "A-123")
print(alumno.presentarse())
print(isinstance(alumno, Persona))            # True


# ---------------------------------------------------------------------
# 3. CLASES ABSTRACTAS / INTERFACES (ABC) y POLIMORFISMO
# ---------------------------------------------------------------------
class Notificador(ABC):
    @abstractmethod
    def enviar(self, destino: str, mensaje: str) -> bool: ...


class NotificadorEmail(Notificador):
    def enviar(self, destino, mensaje):
        print(f"[EMAIL a {destino}] {mensaje}")
        return True


class NotificadorSMS(Notificador):
    def enviar(self, destino, mensaje):
        print(f"[SMS a {destino}] {mensaje}")
        return True


def avisar_a_todos(notificadores: list[Notificador], mensaje: str) -> None:
    for n in notificadores:
        n.enviar("usuario", mensaje)


avisar_a_todos([NotificadorEmail(), NotificadorSMS()], "Tu ticket fue resuelto")
# Notificador()  -> TypeError: no se puede instanciar una clase abstracta


class Figura(ABC):
    @abstractmethod
    def area(self) -> float: ...

    def describir(self) -> str:
        return f"{type(self).__name__} con área {self.area():.2f}"


class Circulo(Figura):
    def __init__(self, radio): self.radio = radio
    def area(self): return math.pi * self.radio ** 2


class Rectangulo(Figura):
    def __init__(self, base, altura): self.base, self.altura = base, altura
    def area(self): return self.base * self.altura


for f in [Circulo(1), Rectangulo(2, 3)]:
    print(f.describir())


# ---------------------------------------------------------------------
# 4. ATRIBUTOS DE CLASE, @classmethod y @staticmethod
# ---------------------------------------------------------------------
class Contador:
    MAXIMO = 100            # atributo de clase (compartido)
    _instancias = 0

    def __init__(self):
        Contador._instancias += 1

    @classmethod
    def cantidad(cls) -> int:          # recibe la clase
        return cls._instancias

    @staticmethod
    def es_valido(n: int) -> bool:     # no recibe ni clase ni instancia
        return 0 <= n <= Contador.MAXIMO


Contador(); Contador()
print(Contador.cantidad(), Contador.es_valido(50))


# ---------------------------------------------------------------------
# 5. ENUM
# ---------------------------------------------------------------------
class EstadoTicket(Enum):
    ABIERTO = "abierto"
    EN_CURSO = "en_curso"
    CERRADO = "cerrado"


estado = EstadoTicket("en_curso")      # desde string (ej: viene de la BD)
print(estado, estado.name, estado.value)


# ---------------------------------------------------------------------
# 6. DATACLASS: genera __init__, __repr__ y __eq__ solos
# ---------------------------------------------------------------------
@dataclass
class Producto:
    nombre: str
    precio: float
    tags: list[str] = field(default_factory=list)

    def con_iva(self) -> float:
        return round(self.precio * 1.21, 2)


p1 = Producto("Mouse", 15000)
p2 = Producto("Mouse", 15000)
print(p1, p1 == p2, p1.con_iva())


# ---------------------------------------------------------------------
# 7. MÉTODOS MÁGICOS (dunder)
# ---------------------------------------------------------------------
class Dinero:
    def __init__(self, monto: float):
        self.monto = monto

    def __str__(self):                 # print(obj)
        return f"${self.monto:,.2f}"

    def __repr__(self):                # representación para debug
        return f"Dinero({self.monto})"

    def __add__(self, otro):           # obj + obj
        return Dinero(self.monto + otro.monto)

    def __eq__(self, otro):            # obj == obj
        return isinstance(otro, Dinero) and self.monto == otro.monto

    def __lt__(self, otro):            # obj < obj (permite sorted)
        return self.monto < otro.monto


print(Dinero(1000) + Dinero(500), sorted([Dinero(3), Dinero(1)]))

# Referencias: los objetos se comparten, no se copian
a = Producto("Teclado", 1000)
b = a
b.precio = 1
print(a.precio)                         # 1 (es el mismo objeto)
c = copy.deepcopy(a)                    # copia independiente


# ---------------------------------------------------------------------
# 8. EJEMPLO INTEGRADOR: Ticket + MesaDeAyuda
# ---------------------------------------------------------------------
class Ticket:
    def __init__(self, titulo: str, prioridad: int = 3):
        if prioridad not in (1, 2, 3):
            raise ValueError("Prioridad entre 1 y 3")
        self.titulo = titulo
        self.prioridad = prioridad
        self._estado = EstadoTicket.ABIERTO

    def tomar(self) -> None:
        if self._estado != EstadoTicket.ABIERTO:
            raise RuntimeError("Solo se puede tomar un ticket abierto")
        self._estado = EstadoTicket.EN_CURSO

    def cerrar(self) -> None:
        if self._estado != EstadoTicket.EN_CURSO:
            raise RuntimeError("Solo se puede cerrar un ticket en curso")
        self._estado = EstadoTicket.CERRADO

    @property
    def estado(self) -> EstadoTicket:
        return self._estado


class MesaDeAyuda:
    def __init__(self):
        self._tickets: list[Ticket] = []

    def agregar(self, t: Ticket) -> None:
        self._tickets.append(t)

    def abiertos(self) -> list[Ticket]:
        return [t for t in self._tickets if t.estado == EstadoTicket.ABIERTO]

    def por_prioridad(self) -> list[Ticket]:
        return sorted(self._tickets, key=lambda t: t.prioridad)


mesa = MesaDeAyuda()
t1 = Ticket("No anda el SIU", 1)
t2 = Ticket("Cambiar contraseña", 3)
mesa.agregar(t1)
mesa.agregar(t2)
t1.tomar()
print("Abiertos:", len(mesa.abiertos()))
for t in mesa.por_prioridad():
    print(f"- [{t.prioridad}] {t.titulo} ({t.estado.value})")

try:
    t2.cerrar()
except RuntimeError as e:
    print("Error:", e)
