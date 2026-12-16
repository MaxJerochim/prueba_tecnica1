# =====================================================================
# 05 - EXCEPCIONES EN PYTHON
# Ejecutar:  python 05_excepciones.py
# =====================================================================
import logging
import sqlite3

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")


# ---------------------------------------------------------------------
# 1. try / except / else / finally
# ---------------------------------------------------------------------
def dividir(a: float, b: float) -> float:
    return a / b          # si b == 0 Python lanza ZeroDivisionError solo


try:
    resultado = dividir(10, 2)
except ZeroDivisionError as e:
    print("Error:", e)
else:
    print("else: se ejecuta si NO hubo error ->", resultado)
finally:
    print("finally: se ejecuta SIEMPRE")

try:
    dividir(1, 0)
except ZeroDivisionError as e:
    print("Error:", e)

# ---------------------------------------------------------------------
# 2. Excepciones comunes
# ---------------------------------------------------------------------
# ValueError     valor inválido (int("abc"))
# TypeError      tipo incorrecto ("a" + 1)
# KeyError       clave inexistente en dict
# IndexError     índice fuera de rango en lista
# AttributeError atributo/método inexistente
# FileNotFoundError, ZeroDivisionError, sqlite3.IntegrityError...


def procesar(valor):
    try:
        numero = int(valor)
        if numero < 0:
            raise ValueError("No se aceptan negativos")   # raise = lanzar
        print("Procesado:", numero)
    except ValueError as e:
        print("Valor inválido:", e)
    except (TypeError, KeyError) as e:                    # varias juntas
        print("Otro error:", e)


procesar("5")
procesar("abc")
procesar("-3")
procesar(None)

datos = {"a": 1}
try:
    datos["b"]
except KeyError as e:
    print("Falta la clave", e)


# ---------------------------------------------------------------------
# 3. Excepciones propias
# ---------------------------------------------------------------------
class MesaDeAyudaError(Exception):
    """Base de los errores de la app."""


class TicketNoEncontrado(MesaDeAyudaError):
    def __init__(self, id_: int):
        super().__init__(f"No existe el ticket #{id_}")
        self.id = id_
        self.status = 404


class ValidacionError(MesaDeAyudaError):
    def __init__(self, errores: dict):
        super().__init__("Datos inválidos")
        self.errores = errores
        self.status = 422


try:
    raise TicketNoEncontrado(99)
except MesaDeAyudaError as e:          # atrapa cualquier subclase
    print(f"{type(e).__name__}: {e} (status {e.status})")


# ---------------------------------------------------------------------
# 4. Encadenar: raise ... from ...
# ---------------------------------------------------------------------
def registrar_usuario():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE u (email TEXT UNIQUE)")
    db.execute("INSERT INTO u VALUES ('a@unq.edu.ar')")
    try:
        db.execute("INSERT INTO u VALUES ('a@unq.edu.ar')")
    except sqlite3.IntegrityError as e:
        raise MesaDeAyudaError("No se pudo registrar el usuario") from e


try:
    registrar_usuario()
except MesaDeAyudaError as e:
    print("Usuario ve:", e)
    print("Log interno:", e.__cause__)


# ---------------------------------------------------------------------
# 5. Context managers (with): liberan recursos aunque haya error
# ---------------------------------------------------------------------
# with open("archivo.txt") as f:   -> cierra el archivo solo
# with conexion:                    -> en sqlite3, commit si va bien / rollback si falla
class Temporizador:
    def __enter__(self):
        print("inicio")
        return self

    def __exit__(self, tipo, valor, traza):
        print("fin (se ejecuta igual con error)")
        return False       # False = no "tragarse" la excepción


try:
    with Temporizador():
        raise ValueError("falla adentro del with")
except ValueError as e:
    print("Capturado:", e)


# ---------------------------------------------------------------------
# 6. Buenas prácticas
# ---------------------------------------------------------------------
# - Atrapar excepciones ESPECÍFICAS, no "except:" pelado ni "except Exception" porque sí.
# - No silenciar con "pass".
# - Usuario: mensaje claro. Log: detalle técnico (logging.exception guarda la traza).
# - EAFP (estilo Python): "es más fácil pedir perdón que permiso":
#       try: valor = datos["clave"]  except KeyError: ...
def a_respuesta_http(e: Exception) -> tuple[int, dict]:
    if isinstance(e, ValidacionError):
        return 422, {"errores": e.errores}
    if isinstance(e, TicketNoEncontrado):
        return 404, {"error": str(e)}
    logging.exception("Error inesperado")      # detalle al log
    return 500, {"error": "Error interno"}


print(a_respuesta_http(ValidacionError({"titulo": "Obligatorio"})))
print(a_respuesta_http(TicketNoEncontrado(5)))
