# =====================================================================
# 07 - OBJETOS + BASE DE DATOS (Modelo, DAO/Repositorio, Servicio)
#
#   Controlador/API  ->  Servicio (reglas de negocio)  ->  DAO (SQL)  ->  BD
#                              usa objetos del Modelo
#
# Ejecutar:  python 07_objetos_y_bd.py
# =====================================================================
from __future__ import annotations

import json
import sqlite3
from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass

ESTADOS = ("abierto", "en_curso", "cerrado")


# ---------------------------------------------------------------------
# 1. CONEXIÓN centralizada
# ---------------------------------------------------------------------
_conexion: sqlite3.Connection | None = None


def obtener_conexion(ruta: str = ":memory:") -> sqlite3.Connection:
    global _conexion
    if _conexion is None:
        _conexion = sqlite3.connect(ruta)
        _conexion.row_factory = sqlite3.Row
    return _conexion


# ---------------------------------------------------------------------
# 2. MODELO: reglas de negocio, sin SQL
# ---------------------------------------------------------------------
@dataclass
class Ticket:
    titulo: str
    descripcion: str = ""
    prioridad: int = 3
    estado: str = "abierto"
    id: int | None = None
    creado_en: str | None = None

    def __post_init__(self):          # validaciones (se ejecuta después del __init__ generado)
        if not self.titulo.strip():
            raise ValueError("El título es obligatorio")
        if self.prioridad not in (1, 2, 3):
            raise ValueError("Prioridad entre 1 y 3")
        if self.estado not in ESTADOS:
            raise ValueError("Estado inválido")

    def tomar(self) -> None:
        if self.estado != "abierto":
            raise RuntimeError("Solo se toma un ticket abierto")
        self.estado = "en_curso"

    def cerrar(self) -> None:
        if self.estado != "en_curso":
            raise RuntimeError("Solo se cierra un ticket en curso")
        self.estado = "cerrado"

    @classmethod
    def desde_fila(cls, f: sqlite3.Row) -> Ticket:
        return cls(**dict(f))       # las columnas coinciden con los atributos

    def a_dict(self) -> dict:
        return asdict(self)


# ---------------------------------------------------------------------
# 3. REPOSITORIO (interfaz) + DAO (implementación con SQL)
# ---------------------------------------------------------------------
class TicketRepositorio(ABC):
    @abstractmethod
    def guardar(self, t: Ticket) -> Ticket: ...
    @abstractmethod
    def buscar_por_id(self, id_: int) -> Ticket | None: ...
    @abstractmethod
    def listar(self, estado: str | None = None) -> list[Ticket]: ...
    @abstractmethod
    def eliminar(self, id_: int) -> bool: ...


class TicketDAO(TicketRepositorio):
    def __init__(self, conn: sqlite3.Connection):    # inyección de dependencia
        self.conn = conn

    def crear_tabla(self) -> None:
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo      TEXT NOT NULL,
                descripcion TEXT DEFAULT '',
                prioridad   INTEGER NOT NULL DEFAULT 3,
                estado      TEXT NOT NULL DEFAULT 'abierto',
                creado_en   TEXT DEFAULT CURRENT_TIMESTAMP
            )""")

    def guardar(self, t: Ticket) -> Ticket:
        with self.conn:      # commit automático
            if t.id is None:
                cur = self.conn.execute(
                    "INSERT INTO tickets (titulo, descripcion, prioridad, estado) VALUES (?, ?, ?, ?)",
                    (t.titulo, t.descripcion, t.prioridad, t.estado))
                t.id = cur.lastrowid
            else:
                self.conn.execute(
                    "UPDATE tickets SET titulo = ?, descripcion = ?, prioridad = ?, estado = ? WHERE id = ?",
                    (t.titulo, t.descripcion, t.prioridad, t.estado, t.id))
        return t

    def buscar_por_id(self, id_: int) -> Ticket | None:
        fila = self.conn.execute("SELECT * FROM tickets WHERE id = ?", (id_,)).fetchone()
        return Ticket.desde_fila(fila) if fila else None

    def listar(self, estado: str | None = None) -> list[Ticket]:
        if estado is None:
            cur = self.conn.execute("SELECT * FROM tickets ORDER BY prioridad, id")
        else:
            cur = self.conn.execute("SELECT * FROM tickets WHERE estado = ? ORDER BY prioridad, id", (estado,))
        return [Ticket.desde_fila(f) for f in cur]

    def eliminar(self, id_: int) -> bool:
        with self.conn:
            return self.conn.execute("DELETE FROM tickets WHERE id = ?", (id_,)).rowcount > 0


# ---------------------------------------------------------------------
# 4. SERVICIO: casos de uso
# ---------------------------------------------------------------------
class TicketNoEncontrado(Exception):
    pass


class MesaDeAyudaService:
    def __init__(self, repo: TicketRepositorio):
        self.repo = repo

    def abrir_ticket(self, titulo: str, descripcion: str, prioridad: int) -> Ticket:
        return self.repo.guardar(Ticket(titulo, descripcion, prioridad))

    def tomar_ticket(self, id_: int) -> Ticket:
        t = self._obtener(id_)
        t.tomar()                    # regla en el modelo
        return self.repo.guardar(t)  # persistencia en el DAO

    def cerrar_ticket(self, id_: int) -> Ticket:
        t = self._obtener(id_)
        t.cerrar()
        return self.repo.guardar(t)

    def pendientes(self) -> list[Ticket]:
        return self.repo.listar("abierto") + self.repo.listar("en_curso")

    def _obtener(self, id_: int) -> Ticket:
        t = self.repo.buscar_por_id(id_)
        if t is None:
            raise TicketNoEncontrado(f"Ticket #{id_} no existe")
        return t


# ---------------------------------------------------------------------
# 5. USO
# ---------------------------------------------------------------------
if __name__ == "__main__":
    dao = TicketDAO(obtener_conexion())
    dao.crear_tabla()
    servicio = MesaDeAyudaService(dao)

    t1 = servicio.abrir_ticket("No anda el SIU", "Da error 500 al loguear", 1)
    t2 = servicio.abrir_ticket("Pedido de cuenta", "Alta de usuario nuevo", 2)
    servicio.abrir_ticket("Cambiar mouse", "", 3)

    servicio.tomar_ticket(t1.id)
    servicio.cerrar_ticket(t1.id)
    servicio.tomar_ticket(t2.id)

    print("Pendientes:")
    for t in servicio.pendientes():
        print(f"  #{t.id} [{t.estado}] {t.titulo}")

    for id_ in (999, t1.id):
        try:
            servicio.cerrar_ticket(id_)
        except (TicketNoEncontrado, RuntimeError) as e:
            print("Error:", e)

    print(json.dumps(dao.buscar_por_id(2).a_dict(), indent=2, ensure_ascii=False))

# En Flask, el controlador haría:
#   @app.post("/tickets")
#   def crear():
#       d = request.get_json()
#       t = servicio.abrir_ticket(d["titulo"], d.get("descripcion", ""), d.get("prioridad", 3))
#       return t.a_dict(), 201
