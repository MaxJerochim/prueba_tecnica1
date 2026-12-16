// =====================================================================
// 08 - JSON EN JAVASCRIPT
// JSON = JavaScript Object Notation: en JS es nativo.
// Ejecutar:  node 08_json.js
// =====================================================================
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

// ---------------------------------------------------------------------
// 1. Objeto -> JSON (JSON.stringify)
// ---------------------------------------------------------------------
const alumno = {
  nombre: "Sofía",
  edad: 22,
  activo: true,
  materias: ["Objetos 1", "Bases de Datos"],
  tutor: null,
  saludar() { return "hola"; },   // las funciones NO se serializan
  sinDefinir: undefined,          // undefined tampoco
};
console.log(JSON.stringify(alumno));
console.log(JSON.stringify(alumno, null, 2));                  // con indentación
console.log(JSON.stringify(alumno, ["nombre", "edad"]));       // solo esos campos

// Fechas -> string ISO
console.log(JSON.stringify({ fecha: new Date("2026-12-21T09:00:00Z") }));

// ---------------------------------------------------------------------
// 2. JSON -> objeto (JSON.parse)
// ---------------------------------------------------------------------
const json = '{"id": 7, "titulo": "No anda el wifi", "tags": ["red", "urgente"]}';
const ticket = JSON.parse(json);
console.log(ticket.titulo, ticket.tags[1]);

// ---------------------------------------------------------------------
// 3. Errores: JSON.parse lanza SyntaxError
// ---------------------------------------------------------------------
try {
  JSON.parse('{"id": 7, "titulo": }');
} catch (e) {
  console.log("JSON inválido:", e.name);
}
// JSON exige comillas DOBLES y claves entre comillas:
// '{nombre: "Ana"}'  -> inválido      '{"nombre": "Ana"}' -> válido

// ---------------------------------------------------------------------
// 4. Clases propias: toJSON y validación al reconstruir
// ---------------------------------------------------------------------
class Ticket {
  #secretoInterno = "no exponer";
  constructor(id, titulo, estado) {
    Object.assign(this, { id, titulo, estado });
  }
  toJSON() {                   // define qué se manda al exterior
    return { id: this.id, titulo: this.titulo, estado: this.estado };
  }
  static desdeJson(texto) {
    const d = JSON.parse(texto);
    for (const campo of ["id", "titulo", "estado"]) {
      if (!(campo in d)) throw new Error(`Falta '${campo}'`);
    }
    return new Ticket(Number(d.id), d.titulo, d.estado);
  }
}
console.log(JSON.stringify([new Ticket(1, "Impresora", "abierto"), new Ticket(2, "Wifi", "cerrado")]));
const t = Ticket.desdeJson('{"id": 3, "titulo": "SIU", "estado": "en_curso"}');
console.log(t instanceof Ticket, JSON.stringify(t));

// Copia profunda rápida (sin funciones ni fechas): JSON.parse(JSON.stringify(obj))
// Mejor hoy: structuredClone(obj)

// ---------------------------------------------------------------------
// 5. Archivos JSON en Node
// ---------------------------------------------------------------------
const archivo = path.join(os.tmpdir(), "config.json");
fs.writeFileSync(archivo, JSON.stringify({ debug: true, version: "1.0" }, null, 2));
const config = JSON.parse(fs.readFileSync(archivo, "utf8"));
console.log("Versión:", config.version);
fs.unlinkSync(archivo);

// ---------------------------------------------------------------------
// 6. JSON con una API (fetch, en el navegador o Node 18+)
// ---------------------------------------------------------------------
// GET
//   const resp = await fetch("/tickets");
//   const tickets = await resp.json();
// POST con body JSON
//   const resp = await fetch("/tickets", {
//     method: "POST",
//     headers: { "Content-Type": "application/json" },
//     body: JSON.stringify({ titulo: "Wifi", prioridad: 1 }),
//   });
//   if (!resp.ok) { const err = await resp.json(); console.log(err); }
