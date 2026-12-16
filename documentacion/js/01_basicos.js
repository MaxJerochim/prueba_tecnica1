// =====================================================================
// 01 - BÁSICOS DE JAVASCRIPT
// Variables y tipos, strings, condicionales, iteración y arrays.
// Ejecutar:  node 01_basicos.js
// =====================================================================

// ---------------------------------------------------------------------
// 1. VARIABLES Y TIPOS
// ---------------------------------------------------------------------
// const: no se puede reasignar (usar por defecto)
// let:   se puede reasignar
// var:   forma vieja, NO usar (alcance raro)
const entero = 42;           // number (no hay int/float separados)
const decimal = 3.14;        // number
let texto = "Hola";          // string
const booleano = true;       // boolean
const nada = null;           // null: "vacío a propósito"
let sinValor;                // undefined: "no asignado"

console.log(typeof entero, typeof texto, typeof booleano, typeof sinValor);
console.log(typeof null);    // "object" (error histórico de JS)

// const con objetos/arrays: no se reasigna, pero el contenido SÍ cambia
const lista = [1, 2];
lista.push(3);               // válido
// lista = [];               // ERROR

// Conversión de tipos
console.log(Number("25"), parseInt("7 manzanas"), parseFloat("19.99"));
console.log(String(100), (100).toString());
console.log(Number("abc"));            // NaN (Not a Number)
console.log(Number.isNaN(Number("abc")));

// == vs === : usar SIEMPRE === (compara tipo y valor)
console.log(0 == "0");       // true  (convierte tipos)
console.log(0 === "0");      // false

// Valores "falsy": false, 0, "", null, undefined, NaN. Todo lo demás es truthy.
if (!"") console.log("string vacío es falsy");

// ?? (nullish): valor por defecto solo si es null/undefined
// || : valor por defecto si es cualquier falsy
const usuario = null;
console.log(usuario ?? "invitado");
console.log(0 || 10, 0 ?? 10);      // 10, 0

// Optional chaining ?. : evita error si algo es null/undefined
const alumnoX = { datos: null };
console.log(alumnoX.datos?.email);  // undefined (sin romper)

// ---------------------------------------------------------------------
// 2. STRINGS
// ---------------------------------------------------------------------
const nombre = "Ana";
console.log("Hola " + nombre);                   // concatenar con +
console.log(`Hola ${nombre}, 2+2=${2 + 2}`);     // template string (backticks)

const frase = "  Universidad Nacional de Quilmes  ";
console.log(frase.length);
console.log(frase.trim());
console.log(frase.toUpperCase(), frase.toLowerCase());
console.log(frase.replace("Quilmes", "UNQ"));
console.log(frase.replaceAll("a", "4"));
console.log("Programador".slice(0, 8));          // Programa
console.log("Hola mundo".indexOf("mundo"));      // 5 (o -1 si no está)
console.log("Hola mundo".includes("mundo"));     // true
console.log("Hola".startsWith("Ho"), "Hola".endsWith("la"));
console.log("ab".repeat(3), "7".padStart(3, "0"));   // ababab 007

const partes = "php,js,python".split(",");       // string -> array
console.log(partes.join(" | "));                 // array -> string

console.log((7.456).toFixed(2));                 // "7.46"
console.log((1234567.891).toLocaleString("es-AR"));   // 1.234.567,891

// ---------------------------------------------------------------------
// 3. CONDICIONALES
// ---------------------------------------------------------------------
const nota = 7;
if (nota >= 7) {
  console.log("Promocionado");
} else if (nota >= 4) {
  console.log("Aprobado");
} else {
  console.log("Desaprobado");
}

// && (y), || (o), ! (no)
if (nota >= 4 && nota <= 10) console.log("Nota válida y aprobada");

// Ternario
const estado = nota >= 4 ? "aprobado" : "desaprobado";
console.log(estado);

// switch (compara con ===)
const prioridad = 2;
switch (prioridad) {
  case 1:
    console.log("alta");
    break;
  case 2:
    console.log("media");
    break;
  default:
    console.log("baja");
}

// Alternativa a switch: objeto como tabla
const etiquetas = { 1: "alta", 2: "media", 3: "baja" };
console.log(etiquetas[prioridad] ?? "desconocida");

// ---------------------------------------------------------------------
// 4. ITERACIÓN
// ---------------------------------------------------------------------
for (let i = 0; i < 3; i++) console.log("for:", i);

let contador = 0;
while (contador < 3) {
  console.log("while:", contador);
  contador++;
}

do {
  console.log("do-while se ejecuta al menos una vez");
} while (false);

const lenguajes = ["php", "js", "python"];

// for...of: recorre VALORES de un array (el más usado)
for (const lenguaje of lenguajes) console.log("for of:", lenguaje);

// con índice
for (const [i, lenguaje] of lenguajes.entries()) console.log(i, lenguaje);

// forEach
lenguajes.forEach((l, i) => console.log(`forEach ${i}: ${l}`));

// for...in: recorre CLAVES de un objeto
const alumno = { nombre: "Ana", nota: 8 };
for (const clave in alumno) console.log(`${clave}: ${alumno[clave]}`);

// break y continue
for (let i = 0; i < 10; i++) {
  if (i % 2 === 0) continue;
  if (i > 7) break;
  console.log("impar:", i);
}

// ---------------------------------------------------------------------
// 5. ARRAYS
// ---------------------------------------------------------------------
const numeros = [5, 3, 8, 1];
numeros.push(10);                    // agrega al final
numeros.unshift(0);                  // agrega al principio
console.log(numeros.pop());          // saca el último
console.log(numeros.shift());        // saca el primero
console.log(numeros, numeros.length, numeros[0], numeros.at(-1));

// Objetos (como arrays asociativos / diccionarios)
const persona = { nombre: "Ana", carrera: "Informática", nota: 8 };
console.log(persona.nombre, persona["carrera"]);
persona.email = "ana@unq.edu.ar";    // agregar propiedad
delete persona.email;                // borrar
console.log("nota" in persona, Object.keys(persona), Object.values(persona));
for (const [clave, valor] of Object.entries(persona)) console.log(clave, "=", valor);

// Array de objetos (lo que llega de una API o una BD)
const alumnos = [
  { nombre: "Ana", nota: 8 },
  { nombre: "Luis", nota: 3 },
  { nombre: "Sofía", nota: 9 },
];

// Búsqueda
console.log(numeros.includes(8), numeros.indexOf(8));
console.log(alumnos.find((a) => a.nota > 8));          // primer elemento que cumple
console.log(alumnos.findIndex((a) => a.nombre === "Luis"));
console.log(alumnos.some((a) => a.nota < 4));          // ¿alguno cumple?
console.log(alumnos.every((a) => a.nota >= 1));        // ¿todos cumplen?

// map / filter / reduce (NO modifican el original)
const dobles = [1, 2, 3].map((n) => n * 2);
const aprobados = alumnos.filter((a) => a.nota >= 4);
const total = alumnos.reduce((acc, a) => acc + a.nota, 0);
const nombres = alumnos.map((a) => a.nombre);
console.log(dobles, aprobados, total, nombres);

// Ordenar: sort MODIFICA el array. Para números hay que pasar comparador
console.log([10, 9, 1].sort());                       // [1, 10, 9] ¡ordena como texto!
console.log([10, 9, 1].sort((a, b) => a - b));        // [1, 9, 10]
const porNota = [...alumnos].sort((a, b) => b.nota - a.nota);   // copia y ordena desc
console.log(porNota);
console.log(["Sofía", "Ana"].sort((a, b) => a.localeCompare(b)));

// Otras
console.log([1, 2, 3, 4, 5].slice(1, 4));    // [2,3,4] (no modifica)
const arr = [1, 2, 3, 4, 5];
arr.splice(1, 2);                             // borra 2 desde índice 1 (modifica)
console.log(arr);                             // [1,4,5]
console.log([1, 2].concat([3, 4]), [...[1, 2], ...[3, 4]]);
console.log([...new Set([1, 1, 2, 3, 3])]);   // únicos
console.log([[1, 2], [3]].flat());
console.log(Math.max(...numeros), Math.min(...numeros));

// Desestructuración y spread
const [primero, segundo, ...resto] = [10, 20, 30, 40];
console.log(primero, segundo, resto);
const { nombre: n, nota: calificacion } = persona;
console.log(n, calificacion);
const personaActualizada = { ...persona, nota: 10 };   // copia con cambio
console.log(personaActualizada);
