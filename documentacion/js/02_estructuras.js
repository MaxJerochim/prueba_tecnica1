// =====================================================================
// 02 - ESTRUCTURAS DE DATOS EN JAVASCRIPT
// Map, Set, pilas, colas, matrices, lista enlazada.
// Ejecutar:  node 02_estructuras.js
// =====================================================================

// ---------------------------------------------------------------------
// 1. DICCIONARIO: objeto {} o Map
// ---------------------------------------------------------------------
// Objeto: claves string, sintaxis cómoda
const telefonos = {};
telefonos["Ana"] = "1111";
telefonos.Luis = "2222";
console.log(telefonos.Ana, "Ana" in telefonos);

// Map: cualquier tipo de clave, mantiene orden, tiene .size
const mapa = new Map();
mapa.set("Ana", "1111");
mapa.set(42, "clave numérica");
console.log(mapa.get("Ana"), mapa.has(42), mapa.size);
mapa.delete(42);
for (const [clave, valor] of mapa) console.log(clave, valor);

// Contar ocurrencias (clásico de entrevista)
const palabras = ["php", "js", "php", "python", "php"];
const conteo = {};
for (const p of palabras) {
  conteo[p] = (conteo[p] ?? 0) + 1;
}
console.log(conteo);   // { php: 3, js: 1, python: 1 }

// Agrupar
const alumnos = [
  { nombre: "Ana", carrera: "Informática" },
  { nombre: "Luis", carrera: "Música" },
  { nombre: "Sofía", carrera: "Informática" },
];
const porCarrera = {};
for (const a of alumnos) {
  (porCarrera[a.carrera] ??= []).push(a.nombre);
}
console.log(porCarrera);
// Con reduce:
const porCarrera2 = alumnos.reduce((acc, a) => {
  acc[a.carrera] = [...(acc[a.carrera] ?? []), a.nombre];
  return acc;
}, {});
console.log(porCarrera2);

// ---------------------------------------------------------------------
// 2. PILA (LIFO) -> array con push / pop
// ---------------------------------------------------------------------
const pila = [];
pila.push("a");
pila.push("b");
pila.push("c");
console.log(pila.pop());          // c
console.log(pila.at(-1));         // b (tope sin sacar)

function balanceado(s) {
  const pares = { ")": "(", "]": "[", "}": "{" };
  const p = [];
  for (const c of s) {
    if ("([{".includes(c)) p.push(c);
    else if (c in pares) {
      if (p.pop() !== pares[c]) return false;
    }
  }
  return p.length === 0;
}
console.log(balanceado("{[()]}"), balanceado("([)]"));   // true false

// ---------------------------------------------------------------------
// 3. COLA (FIFO) -> array con push / shift
// ---------------------------------------------------------------------
const cola = [];
cola.push("ticket1");
cola.push("ticket2");
console.log(cola.shift());        // ticket1
// (shift es O(n); para colas enormes se usa una clase con índices)

// Cola de prioridad simple: insertar ordenado
class ColaPrioridad {
  #items = [];   // # = atributo privado
  insertar(valor, prioridad) {
    this.#items.push({ valor, prioridad });
    this.#items.sort((a, b) => b.prioridad - a.prioridad);
  }
  extraer() { return this.#items.shift()?.valor; }
  get vacia() { return this.#items.length === 0; }
}
const pq = new ColaPrioridad();
pq.insertar("ticket baja", 1);
pq.insertar("ticket urgente", 10);
pq.insertar("ticket media", 5);
while (!pq.vacia) console.log(pq.extraer());

// ---------------------------------------------------------------------
// 4. CONJUNTO -> Set (sin repetidos, búsqueda rápida)
// ---------------------------------------------------------------------
const set = new Set([3, 1, 3, 2, 1]);
set.add(5);
console.log(set, set.has(3), set.size);
console.log([...set]);            // a array

const a = new Set([1, 2, 3, 4]);
const b = new Set([3, 4, 5]);
console.log([...a].filter((x) => b.has(x)));    // intersección [3,4]
console.log([...a].filter((x) => !b.has(x)));   // diferencia  [1,2]
console.log([...new Set([...a, ...b])]);         // unión       [1..5]

// ---------------------------------------------------------------------
// 5. MATRIZ
// ---------------------------------------------------------------------
const matriz = [
  [1, 2, 3],
  [4, 5, 6],
];
console.log(matriz[1][2]);   // 6
for (const fila of matriz) console.log(fila.join(" "));
const ceros = Array.from({ length: 2 }, () => Array(3).fill(0));
console.log(ceros);

// ---------------------------------------------------------------------
// 6. LISTA ENLAZADA
// ---------------------------------------------------------------------
class Nodo {
  constructor(valor, siguiente = null) {
    this.valor = valor;
    this.siguiente = siguiente;
  }
}

class ListaEnlazada {
  #cabeza = null;
  #tamanio = 0;

  agregarAlPrincipio(valor) {
    this.#cabeza = new Nodo(valor, this.#cabeza);
    this.#tamanio++;
  }

  aArray() {
    const res = [];
    for (let n = this.#cabeza; n !== null; n = n.siguiente) res.push(n.valor);
    return res;
  }

  get tamanio() { return this.#tamanio; }
}

const lista = new ListaEnlazada();
lista.agregarAlPrincipio(3);
lista.agregarAlPrincipio(2);
lista.agregarAlPrincipio(1);
console.log(lista.aArray(), lista.tamanio);
