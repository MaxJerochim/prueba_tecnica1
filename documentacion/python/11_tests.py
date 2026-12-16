# =====================================================================
# 11 - TESTS EN PYTHON
# unittest viene incluido. En proyectos reales se usa mucho pytest
# (pip install pytest), que es más corto: ver comentario al final.
# Ejecutar:  python 11_tests.py      (o:  python -m unittest 11_tests.py -v)
# =====================================================================
import unittest
from unittest.mock import Mock


# ---------------------------------------------------------------------
# Código a testear
# ---------------------------------------------------------------------
def promedio_aprobados(alumnos: list[dict], carrera: str) -> float:
    notas = [a["nota"] for a in alumnos if a["carrera"] == carrera and a["nota"] >= 4]
    return sum(notas) / len(notas) if notas else 0


class Ticket:
    def __init__(self):
        self.estado = "abierto"

    def tomar(self):
        if self.estado != "abierto":
            raise RuntimeError("No está abierto")
        self.estado = "en_curso"

    def cerrar(self):
        if self.estado != "en_curso":
            raise RuntimeError("No está en curso")
        self.estado = "cerrado"


class MesaDeAyuda:
    def __init__(self, repo):
        self.repo = repo

    def cerrar(self, id_):
        t = self.repo.buscar(id_)
        if t is None:
            raise LookupError("No existe")
        t.cerrar()
        self.repo.guardar(t)


# ---------------------------------------------------------------------
# Tests: clases que heredan de TestCase; cada método test_* es un test
# Patrón AAA: Arrange (preparar), Act (ejecutar), Assert (verificar)
# ---------------------------------------------------------------------
class TestPromedioAprobados(unittest.TestCase):
    def setUp(self):                     # se ejecuta antes de CADA test
        self.alumnos = [
            {"carrera": "Informática", "nota": 8},
            {"carrera": "Música", "nota": 5},
            {"carrera": "Informática", "nota": 9},
            {"carrera": "Informática", "nota": 3},
        ]

    def test_promedia_solo_aprobados_de_la_carrera(self):
        self.assertEqual(promedio_aprobados(self.alumnos, "Informática"), 8.5)

    def test_carrera_inexistente_devuelve_0(self):
        self.assertEqual(promedio_aprobados(self.alumnos, "Medicina"), 0)

    def test_lista_vacia_devuelve_0(self):
        self.assertEqual(promedio_aprobados([], "X"), 0)

    def test_un_4_cuenta_como_aprobado(self):
        self.assertEqual(promedio_aprobados([{"carrera": "X", "nota": 4}], "X"), 4)


class TestTicket(unittest.TestCase):
    def setUp(self):
        self.ticket = Ticket()

    def test_empieza_abierto(self):
        self.assertEqual(self.ticket.estado, "abierto")

    def test_tomar_y_cerrar(self):
        self.ticket.tomar()
        self.ticket.cerrar()
        self.assertEqual(self.ticket.estado, "cerrado")

    def test_no_se_puede_cerrar_abierto(self):
        with self.assertRaises(RuntimeError):
            self.ticket.cerrar()


class TestMesaDeAyudaConMock(unittest.TestCase):
    """El servicio se testea SIN base de datos usando un repositorio simulado (Mock)."""

    def test_cerrar_guarda_el_ticket(self):
        t = Ticket()
        t.tomar()
        repo = Mock()
        repo.buscar.return_value = t            # lo que "devuelve" el repo falso

        MesaDeAyuda(repo).cerrar(1)

        repo.buscar.assert_called_once_with(1)
        repo.guardar.assert_called_once_with(t)
        self.assertEqual(t.estado, "cerrado")

    def test_ticket_inexistente(self):
        repo = Mock()
        repo.buscar.return_value = None
        with self.assertRaises(LookupError):
            MesaDeAyuda(repo).cerrar(99)
        repo.guardar.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Asserts más usados de unittest:
#   assertEqual, assertNotEqual, assertTrue, assertFalse, assertIsNone,
#   assertIn, assertRaises, assertAlmostEqual (floats)
#
# Lo mismo con pytest (archivo test_algo.py, correr: pytest):
#   def test_promedio():
#       assert promedio_aprobados(alumnos, "Informática") == 8.5
#   def test_no_se_puede_cerrar_abierto():
#       with pytest.raises(RuntimeError):
#           Ticket().cerrar()
