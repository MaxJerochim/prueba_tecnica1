// =====================================================================
// 03 - FUNCIONES EN JAVASCRIPT
// Incluye asincronía (callbacks, promesas, async/await): MUY importante en JS.
// Ejecutar:  node 03_funciones.js
// =====================================================================

// ---------------------------------------------------------------------
// 1. Formas de declarar
// ---------------------------------------------------------------------
function sumar(a, b) {            // declaración (se puede usar antes de definirla)
  return a + b;
}

const restar = function (a, b) {  // expresión
  return a - b;
};

const multiplicar = (a, b) => a * b;          // arrow function, retorno implícito
const cuadrado = (n) => {                     // arrow con bloque: necesita return
  return n * n;
};

console.log(sumar(2, 3), restar(5, 1), multiplicar(2, 4), cuadrado(4));

// ---------------------------------------------------------------------
// 2. Parámetros por defecto, rest, spread, objeto como parámetro
// ---------------------------------------------------------------------
function saludar(nombre = "invitado", titulo = null) {
  return titulo ? `Hola ${titulo} ${nombre}` : `Hola ${nombre}`;
}
console.log(saludar(), saludar("Pérez", "Dr."));

function promedio(...numeros) {   // rest: junta los argumentos en un array
  if (numeros.length === 0) return 0;
  return numeros.reduce((a, b) => a + b, 0) / numeros.length;
}
console.log(promedio(8, 9, 10), promedio(...[4, 6]));   // spread

// Parámetro objeto desestructurado ("argumentos con nombre")
function crearTicket({ titulo, prioridad = 3, descripcion = "" }) {
  return { titulo, prioridad, descripcion };
}
console.log(crearTicket({ titulo: "Wifi", prioridad: 1 }));

// ---------------------------------------------------------------------
// 3. Valor vs referencia
// ---------------------------------------------------------------------
function cambiar(n, obj) {
  n = 100;            // primitivo: copia, no afecta afuera
  obj.valor = 100;    // objeto: se modifica el original
}
let num = 1;
const o = { valor: 1 };
cambiar(num, o);
console.log(num, o.valor);   // 1 100

// ---------------------------------------------------------------------
// 4. Devolver varios valores
// ---------------------------------------------------------------------
const minMax = (nums) => [Math.min(...nums), Math.max(...nums)];
const [menor, mayor] = minMax([4, 9, 1]);
console.log(menor, mayor);

// ---------------------------------------------------------------------
// 5. Funciones de orden superior y closures
// ---------------------------------------------------------------------
function aplicarATodos(lista, f) {     // recibe una función
  return lista.map(f);
}
console.log(aplicarATodos([1, 2, 3], cuadrado));

function crearMultiplicador(factor) {  // devuelve una función
  return (n) => n * factor;            // "recuerda" factor -> closure
}
const triple = crearMultiplicador(3);
console.log(triple(5));

function crearContador() {
  let cuenta = 0;                      // privado gracias al closure
  return { incrementar: () => ++cuenta, valor: () => cuenta };
}
const c = crearContador();
c.incrementar(); c.incrementar();
console.log(c.valor());   // 2

// ---------------------------------------------------------------------
// 6. Recursión
// ---------------------------------------------------------------------
const factorial = (n) => (n <= 1 ? 1 : n * factorial(n - 1));
const fibonacci = (n) => (n < 2 ? n : fibonacci(n - 1) + fibonacci(n - 2));
console.log(factorial(5), fibonacci(10));

// ---------------------------------------------------------------------
// 7. Ejemplo integrador: promedio de aprobados
// ---------------------------------------------------------------------
function promedioAprobados(alumnos, carrera) {
  const notas = alumnos
    .filter((a) => a.carrera === carrera && a.nota >= 4)
    .map((a) => a.nota);
  return notas.length ? notas.reduce((a, b) => a + b, 0) / notas.length : 0;
}
const alumnos = [
  { nombre: "Ana", carrera: "Informática", nota: 8 },
  { nombre: "Luis", carrera: "Música", nota: 5 },
  { nombre: "Sofía", carrera: "Informática", nota: 9 },
  { nombre: "Pedro", carrera: "Informática", nota: 3 },
];
console.log(promedioAprobados(alumnos, "Informática"), promedioAprobados(alumnos, "Medicina"));

// ---------------------------------------------------------------------
// 8. ASINCRONÍA (clave en JS: fetch, bases de datos, archivos)
// ---------------------------------------------------------------------
// JS tiene un solo hilo. Las operaciones lentas NO bloquean:
// se registran y su resultado llega después (event loop).

// 8a. Callback (forma vieja)
setTimeout(() => console.log("[callback] esto se imprime al final"), 0);
console.log("[callback] esto se imprime primero");

// 8b. Promesa: objeto que representa un valor futuro (pendiente -> cumplida | rechazada)
function buscarUsuario(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (id === 1) resolve({ id: 1, nombre: "Ana" });
      else reject(new Error(`Usuario ${id} no existe`));
    }, 100);
  });
}

buscarUsuario(1)
  .then((u) => console.log("[then]", u.nombre))
  .catch((e) => console.log("[catch]", e.message))
  .finally(() => console.log("[finally] terminó"));

// 8c. async / await: lo mismo pero se lee como código secuencial
async function main() {
  try {
    const u = await buscarUsuario(1);          // espera sin bloquear
    console.log("[await]", u.nombre);
    await buscarUsuario(99);                   // rechaza -> va al catch
  } catch (e) {
    console.log("[await catch]", e.message);
  }

  // Varias en paralelo
  const resultados = await Promise.all([buscarUsuario(1), buscarUsuario(1)]);
  console.log("[Promise.all]", resultados.length);

  // Que no falle todo si una falla
  const estados = await Promise.allSettled([buscarUsuario(1), buscarUsuario(2)]);
  console.log("[allSettled]", estados.map((e) => e.status));

  // Uso real con fetch (navegador o Node 18+):
  // const resp = await fetch("https://api.ejemplo.com/tickets");
  // if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
  // const datos = await resp.json();
}
main();
