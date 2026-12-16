// =====================================================================
// 06 - BASE DE DATOS EN NODE.JS (SQL)
// Usamos el módulo SQLite que trae Node (node:sqlite) para no instalar nada.
// Requiere Node 22.13 o superior (muestra un aviso "ExperimentalWarning": es normal).
// Alternativa con npm (API casi idéntica):  npm install better-sqlite3
//     const Database = require("better-sqlite3");  const db = new Database(":memory:");
// Para MySQL se usa:  npm install mysql2   (ver comentario al final)
// Ejecutar:  node 06_base_de_datos.js
// =====================================================================
const { DatabaseSync } = require("node:sqlite");

// ---------------------------------------------------------------------
// 1. CONEXIÓN
// ---------------------------------------------------------------------
const db = new DatabaseSync(":memory:");     // en memoria
// const db = new DatabaseSync("app.db");    // en archivo

// ---------------------------------------------------------------------
// 2. CREAR TABLAS
// ---------------------------------------------------------------------
db.exec(`
  CREATE TABLE carreras (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE
  );
  CREATE TABLE alumnos (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre     TEXT NOT NULL,
    email      TEXT UNIQUE,
    nota       INTEGER CHECK (nota BETWEEN 1 AND 10),
    carrera_id INTEGER REFERENCES carreras(id)
  );
`);

// ---------------------------------------------------------------------
// 3. INSERT con consultas preparadas (evitan inyección SQL)
// ---------------------------------------------------------------------
// NUNCA:  db.exec(`INSERT ... VALUES ('${nombre}')`)
const insCarrera = db.prepare("INSERT INTO carreras (nombre) VALUES (?)");
for (const c of ["Informática", "Música", "Biotecnología"]) insCarrera.run(c);

const insAlumno = db.prepare(
  "INSERT INTO alumnos (nombre, email, nota, carrera_id) VALUES (:nombre, :email, :nota, :carrera)"
);
insAlumno.run({ nombre: "Ana", email: "ana@unq.edu.ar", nota: 8, carrera: 1 });
insAlumno.run({ nombre: "Luis", email: "luis@unq.edu.ar", nota: 5, carrera: 2 });
insAlumno.run({ nombre: "Sofía", email: "sofia@unq.edu.ar", nota: 9, carrera: 1 });
const r = insAlumno.run({ nombre: "Pedro", email: "pedro@unq.edu.ar", nota: 3, carrera: 1 });
console.log("Último id:", r.lastInsertRowid, "- filas afectadas:", r.changes);

// ---------------------------------------------------------------------
// 4. SELECT
// ---------------------------------------------------------------------
const aprobados = db.prepare("SELECT nombre, nota FROM alumnos WHERE nota >= ? ORDER BY nota DESC").all(4);
for (const fila of aprobados) console.log(`${fila.nombre}: ${fila.nota}`);

const ana = db.prepare("SELECT * FROM alumnos WHERE email = ?").get("ana@unq.edu.ar");   // una fila o undefined
console.log({ ...ana });

const { total } = db.prepare("SELECT COUNT(*) AS total FROM alumnos").get();
console.log("Total alumnos:", total);

// ---------------------------------------------------------------------
// 5. JOIN, GROUP BY, HAVING, subconsultas
// ---------------------------------------------------------------------
const resumen = db.prepare(`
  SELECT c.nombre AS carrera,
         COUNT(a.id)           AS cantidad,
         ROUND(AVG(a.nota), 2) AS promedio
  FROM carreras c
  LEFT JOIN alumnos a ON a.carrera_id = c.id
  GROUP BY c.id, c.nombre
  ORDER BY cantidad DESC
`).all();
console.table(resumen.map((f) => ({ ...f })));

console.log(db.prepare("SELECT carrera_id, COUNT(*) AS cant FROM alumnos GROUP BY carrera_id HAVING COUNT(*) > 1").all());
console.log(db.prepare("SELECT nombre, nota FROM alumnos WHERE nota > (SELECT AVG(nota) FROM alumnos)").all());

// ---------------------------------------------------------------------
// 6. UPDATE y DELETE
// ---------------------------------------------------------------------
console.log("Actualizadas:", db.prepare("UPDATE alumnos SET nota = ? WHERE nombre = ?").run(4, "Pedro").changes);
console.log("Borradas:", db.prepare("DELETE FROM alumnos WHERE id = ?").run(2).changes);

// ---------------------------------------------------------------------
// 7. TRANSACCIONES
// ---------------------------------------------------------------------
try {
  db.exec("BEGIN");
  insAlumno.run({ nombre: "Laura", email: "laura@unq.edu.ar", nota: 7, carrera: 1 });
  insAlumno.run({ nombre: "Copia", email: "ana@unq.edu.ar", nota: 7, carrera: 1 });   // duplicado
  db.exec("COMMIT");
} catch (e) {
  db.exec("ROLLBACK");   // deshace también a Laura
  console.log("Transacción cancelada:", e.message);
}
console.log("Alumnos:", db.prepare("SELECT COUNT(*) AS n FROM alumnos").get().n);

db.close();

// ---------------------------------------------------------------------
// 8. MySQL con mysql2 (asíncrono, con promesas)
// ---------------------------------------------------------------------
// const mysql = require("mysql2/promise");
// const pool = mysql.createPool({ host: "localhost", user: "root", password: "", database: "unq" });
// const [filas] = await pool.execute("SELECT * FROM alumnos WHERE nota >= ?", [4]);
// const [res] = await pool.execute("INSERT INTO alumnos (nombre) VALUES (?)", ["Ana"]);
// console.log(res.insertId);
// Con MongoDB (NoSQL):  npm install mongodb
// const col = client.db("unq").collection("alumnos");
// await col.insertOne({ nombre: "Ana", materias: ["Objetos", "BD"] });
// await col.find({ nota: { $gte: 4 } }).toArray();
