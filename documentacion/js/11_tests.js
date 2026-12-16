// =====================================================================
// 11 - TESTS EN JAVASCRIPT
// Node trae su propio test runner (node:test) y assert: no hace falta instalar nada.
// En proyectos reales también se usa Jest o Vitest (sintaxis muy parecida).
// Ejecutar:  node --test 11_tests.js      (o simplemente: node 11_tests.js)
// =====================================================================
const { test, describe, beforeEach } = require("node:test");
const assert = require("node:assert/strict");

// ---------------------------------------------------------------------
// Código a testear
// ---------------------------------------------------------------------
function promedioAprobados(alumnos, carrera) {
  const notas = alumnos.filter((a) => a.carrera === carrera && a.nota >= 4).map((a) => a.nota);
  return notas.length ? notas.reduce((x, y) => x + y, 0) / notas.length : 0;
}

class Ticket {
  #estado = "abierto";
  tomar() {
    if (this.#estado !== "abierto") throw new Error("No está abierto");
    this.#estado = "en_curso";
  }
  cerrar() {
    if (this.#estado !== "en_curso") throw new Error("No está en curso");
    this.#estado = "cerrado";
  }
  get estado() { return this.#estado; }
}

// Servicio que depende de un repositorio (para mostrar un "fake")
class MesaDeAyuda {
  constructor(repo) { this.repo = repo; }
  cerrar(id) {
    const t = this.repo.buscar(id);
    if (!t) throw new Error("No existe");
    t.cerrar();
    this.repo.guardar(t);
  }
}

// ---------------------------------------------------------------------
// Tests (patrón AAA: Arrange, Act, Assert)
// ---------------------------------------------------------------------
describe("promedioAprobados", () => {
  const alumnos = [
    { carrera: "Informática", nota: 8 },
    { carrera: "Música", nota: 5 },
    { carrera: "Informática", nota: 9 },
    { carrera: "Informática", nota: 3 },
  ];

  test("promedia solo los aprobados de la carrera", () => {
    assert.equal(promedioAprobados(alumnos, "Informática"), 8.5);
  });

  test("devuelve 0 si la carrera no existe", () => {
    assert.equal(promedioAprobados(alumnos, "Medicina"), 0);
  });

  test("devuelve 0 con lista vacía", () => {
    assert.equal(promedioAprobados([], "X"), 0);
  });

  test("un 4 cuenta como aprobado (valor límite)", () => {
    assert.equal(promedioAprobados([{ carrera: "X", nota: 4 }], "X"), 4);
  });
});

describe("Ticket", () => {
  let ticket;
  beforeEach(() => { ticket = new Ticket(); });   // ticket nuevo antes de cada test

  test("empieza abierto", () => {
    assert.equal(ticket.estado, "abierto");
  });

  test("tomar y cerrar lo deja cerrado", () => {
    ticket.tomar();
    ticket.cerrar();
    assert.equal(ticket.estado, "cerrado");
  });

  test("no se puede cerrar un ticket abierto", () => {
    assert.throws(() => ticket.cerrar(), /No está en curso/);
  });
});

describe("MesaDeAyuda con repositorio falso (sin base de datos)", () => {
  test("cerrar guarda el ticket cerrado", () => {
    const t = new Ticket();
    t.tomar();
    const guardados = [];
    const repoFalso = {                       // "fake": imita al DAO real
      buscar: (id) => (id === 1 ? t : null),
      guardar: (x) => guardados.push(x),
    };

    new MesaDeAyuda(repoFalso).cerrar(1);

    assert.equal(guardados.length, 1);
    assert.equal(guardados[0].estado, "cerrado");
  });

  test("falla si el ticket no existe", () => {
    const repoFalso = { buscar: () => null, guardar: () => {} };
    assert.throws(() => new MesaDeAyuda(repoFalso).cerrar(99), /No existe/);
  });
});

// Asserts más usados:
//   assert.equal(a, b)             igualdad estricta (con /strict)
//   assert.deepEqual(obj1, obj2)   compara objetos/arrays por contenido
//   assert.ok(valor)               que sea truthy
//   assert.throws(fn, /msj/)       que lance error
//   await assert.rejects(promesa)  que la promesa falle
//
// Con Jest sería igual pero con expect:
//   expect(promedioAprobados(alumnos, "Informática")).toBe(8.5);
//   expect(() => ticket.cerrar()).toThrow("No está en curso");
