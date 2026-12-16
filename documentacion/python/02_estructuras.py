# =====================================================================
# 02 - ESTRUCTURAS DE DATOS EN PYTHON
# dict, set, tuple, pilas, colas (deque), heapq, collections, lista enlazada.
# Ejecutar:  python 02_estructuras.py
# =====================================================================
from collections import Counter, defaultdict, deque
import heapq

# ---------------------------------------------------------------------
# 1. DICCIONARIO (dict)
# ---------------------------------------------------------------------
telefonos = {}
telefonos["Ana"] = "1111"
telefonos["Luis"] = "2222"
print(telefonos["Ana"], "Ana" in telefonos)
print(telefonos.get("Pedro"), telefonos.get("Pedro", "sin teléfono"))   # sin error si no existe
# telefonos["Pedro"]  -> KeyError
del telefonos["Luis"]
print(list(telefonos.keys()), list(telefonos.values()), list(telefonos.items()))

# Dict comprehension
cuadrados = {n: n * n for n in range(5)}
print(cuadrados)

# Contar ocurrencias
palabras = ["php", "js", "php", "python", "php"]
conteo = {}
for p in palabras:
    conteo[p] = conteo.get(p, 0) + 1
print(conteo)
print(Counter(palabras))                  # ya hecho
print(Counter(palabras).most_common(1))   # [('php', 3)]

# Agrupar
alumnos = [
    {"nombre": "Ana", "carrera": "Informática"},
    {"nombre": "Luis", "carrera": "Música"},
    {"nombre": "Sofía", "carrera": "Informática"},
]
por_carrera = defaultdict(list)           # crea la lista sola si la clave no existe
for a in alumnos:
    por_carrera[a["carrera"]].append(a["nombre"])
print(dict(por_carrera))

# Unir diccionarios
base = {"a": 1}
extra = {"b": 2}
print({**base, **extra}, base | extra)

# ---------------------------------------------------------------------
# 2. PILA (LIFO) -> lista con append / pop
# ---------------------------------------------------------------------
pila = []
pila.append("a")
pila.append("b")
pila.append("c")
print(pila.pop())     # c
print(pila[-1])       # b (tope)


def balanceado(s: str) -> bool:
    pares = {")": "(", "]": "[", "}": "{"}
    p = []
    for c in s:
        if c in "([{":
            p.append(c)
        elif c in pares:
            if not p or p.pop() != pares[c]:
                return False
    return not p


print(balanceado("{[()]}"), balanceado("([)]"))

# ---------------------------------------------------------------------
# 3. COLA (FIFO) -> deque (list.pop(0) es lento)
# ---------------------------------------------------------------------
cola = deque()
cola.append("ticket1")
cola.append("ticket2")
print(cola.popleft())     # ticket1
print(len(cola))

# Cola de prioridad -> heapq (saca el MENOR primero)
pq = []
heapq.heappush(pq, (3, "ticket baja"))
heapq.heappush(pq, (1, "ticket urgente"))
heapq.heappush(pq, (2, "ticket media"))
while pq:
    prioridad, ticket = heapq.heappop(pq)
    print(prioridad, ticket)

# ---------------------------------------------------------------------
# 4. CONJUNTO (set)
# ---------------------------------------------------------------------
s = {3, 1, 3, 2, 1}
s.add(5)
s.discard(10)           # no falla si no está (remove sí fallaría)
print(s, 3 in s, len(s))

a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a & b, a - b, a | b, a ^ b)   # intersección, diferencia, unión, diferencia simétrica
vacio = set()                       # {} es un dict vacío, no un set

# ---------------------------------------------------------------------
# 5. TUPLA (inmutable; sirve como clave de dict)
# ---------------------------------------------------------------------
coordenada = (10, 20)
distancias = {(0, 0): "origen", (10, 20): "punto A"}
print(distancias[coordenada])

# ---------------------------------------------------------------------
# 6. MATRIZ
# ---------------------------------------------------------------------
matriz = [[1, 2, 3], [4, 5, 6]]
print(matriz[1][2])
for fila in matriz:
    print(" ".join(str(x) for x in fila))
ceros = [[0] * 3 for _ in range(2)]     # ojo: [[0]*3]*2 comparte la misma fila
print(ceros)
transpuesta = [list(col) for col in zip(*matriz)]
print(transpuesta)

# ---------------------------------------------------------------------
# 7. LISTA ENLAZADA
# ---------------------------------------------------------------------
class Nodo:
    def __init__(self, valor, siguiente=None):
        self.valor = valor
        self.siguiente = siguiente


class ListaEnlazada:
    def __init__(self):
        self._cabeza = None
        self._tamanio = 0

    def agregar_al_principio(self, valor):
        self._cabeza = Nodo(valor, self._cabeza)
        self._tamanio += 1

    def __iter__(self):                 # permite usar for sobre la lista
        n = self._cabeza
        while n is not None:
            yield n.valor
            n = n.siguiente

    def __len__(self):                  # permite usar len()
        return self._tamanio


lista = ListaEnlazada()
for v in (3, 2, 1):
    lista.agregar_al_principio(v)
print(list(lista), len(lista))
