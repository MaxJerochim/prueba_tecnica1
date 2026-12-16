// =====================================================================
// 07 - OBJETOS + BASE DE DATOS (Modelo, DAO/Repositorio, Servicio)
//
//   Controlador/API  ->  Servicio (reglas de negocio)  ->  DAO (SQL)  ->  BD
//                              usa objetos del Modelo
//
// Ejecutar:  node 07_objetos_y_bd.js   (Node 22.13+)
// =====================================================================
const { DatabaseSync } = require("node:sqlite");

// ---------------------------------------------------------------------
// 1. CONEXIÓN centralizada
// ---------------------------------------------------------------------
let conexion = null;
function obtenerConexion(ruta = ":memory:") {
  if (!conexion) conexion = new DatabaseSync(ruta);
  return conexion;
}

// ---------------------------------------------------------------------
// 2. MODELO: reglas de negocio, sin SQL
// ---------------------------------------------------------------------
const ESTADOS = ["abierto", "en_curso", "cerrado"];

class Ticket {
  constructor({ titulo, descripcion = "", prioridad = 3, estado = "abierto", id = null, creadoEn = null }) {
    if (!titulo || !titulo.trim()) throw new Error("El título es obligatorio");
    if (![1, 2, 3].includes(prioridad)) throw new Error("Prioridad entre 1 y 3");
    if (!ESTADOS.includes(estado)) throw new Error("Estado inválido");
    Object.assign(this, { id, titulo, descripcion, prioridad, estado, creadoEn });
  }

  tomar() {
    if (this.estado !== "abierto") throw new Error("Solo se toma un ticket abierto");
    this.estado = "en_curso";
  }

  cerrar() {
    if (this.estado !== "en_curso") throw new Error("Solo se cierra un ticket en curso");
    this.estado = "cerrado";
  }

  // fila de BD (snake_case) -> objeto
  static desdeFila(f) {
    return new Ticket({
      id: f.id, titulo: f.titulo, descripcion: f.descripcion,
      prioridad: f.prioridad, estado: f.estado, creadoEn: f.creado_en,
    });
  }

  // JSON.stringify usa toJSON si existe
  toJSON() {
    const { id, titulo, descripcion, prioridad, estado, creadoEn } = this;
    return { id, titulo, descripcion, prioridad, estado, creadoEn };
  }
}

// ---------------------------------------------------------------------
// 3. DAO: TODO el SQL acá
// ---------------------------------------------------------------------
class TicketDAO {
  constructor(db) { this.db = db; }   // inyección de dependencia

  crearTabla() {
    this.db.exec(`
      CREATE TABLE IF NOT EXISTS tickets (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo      TEXT NOT NULL,
        descripcion TEXT DEFAULT '',
        prioridad   INTEGER NOT NULL DEFAULT 3,
        estado      TEXT NOT NULL DEFAULT 'abierto',
        creado_en   TEXT DEFAULT CURRENT_TIMESTAMP
      )`);
  }

  guardar(t) {
    if (t.id === null) {
      const r = this.db
        .prepare("INSERT INTO tickets (titulo, descripcion, prioridad, estado) VALUES (?, ?, ?, ?)")
        .run(t.titulo, t.descripcion, t.prioridad, t.estado);
      t.id = Number(r.lastInsertRowid);
    } else {
      this.db
        .prepare("UPDATE tickets SET titulo = ?, descripcion = ?, prioridad = ?, estado = ? WHERE id = ?")
        .run(t.titulo, t.descripcion, t.prioridad, t.estado, t.id);
    }
    return t;
  }

  buscarPorId(id) {
    const fila = this.db.prepare("SELECT * FROM tickets WHERE id = ?").get(id);
    return fila ? Ticket.desdeFila(fila) : null;
  }

  listar(estado = null) {
    const filas = estado
      ? this.db.prepare("SELECT * FROM tickets WHERE estado = ? ORDER BY prioridad, id").all(estado)
      : this.db.prepare("SELECT * FROM tickets ORDER BY prioridad, id").all();
    return filas.map(Ticket.desdeFila);
  }

  eliminar(id) {
    return this.db.prepare("DELETE FROM tickets WHERE id = ?").run(id).changes > 0;
  }
}

// ---------------------------------------------------------------------
// 4. SERVICIO: casos de uso
// ---------------------------------------------------------------------
class TicketNoEncontrado extends Error {}

class MesaDeAyudaService {
  constructor(repo) { this.repo = repo; }   // cualquier objeto con guardar/buscarPorId/listar

  abrirTicket(titulo, descripcion, prioridad) {
    return this.repo.guardar(new Ticket({ titulo, descripcion, prioridad }));
  }

  tomarTicket(id) {
    const t = this.#obtener(id);
    t.tomar();
    return this.repo.guardar(t);
  }

  cerrarTicket(id) {
    const t = this.#obtener(id);
    t.cerrar();
    return this.repo.guardar(t);
  }

  pendientes() {
    return [...this.repo.listar("abierto"), ...this.repo.listar("en_curso")];
  }

  #obtener(id) {
    const t = this.repo.buscarPorId(id);
    if (!t) throw new TicketNoEncontrado(`Ticket #${id} no existe`);
    return t;
  }
}

// ---------------------------------------------------------------------
// 5. USO
// ---------------------------------------------------------------------
const dao = new TicketDAO(obtenerConexion());
dao.crearTabla();
const servicio = new MesaDeAyudaService(dao);

const t1 = servicio.abrirTicket("No anda el SIU", "Da error 500 al loguear", 1);
const t2 = servicio.abrirTicket("Pedido de cuenta", "Alta de usuario nuevo", 2);
servicio.abrirTicket("Cambiar mouse", "", 3);

servicio.tomarTicket(t1.id);
servicio.cerrarTicket(t1.id);
servicio.tomarTicket(t2.id);

console.log("Pendientes:");
for (const t of servicio.pendientes()) console.log(`  #${t.id} [${t.estado}] ${t.titulo}`);

for (const id of [999, t1.id]) {
  try {
    servicio.cerrarTicket(id);
  } catch (e) {
    console.log("Error:", e.message);
  }
}

console.log(JSON.stringify(dao.buscarPorId(2), null, 2));

// En Node real con Express, el controlador haría:
//   app.post("/tickets", (req, res) => {
//     const t = servicio.abrirTicket(req.body.titulo, req.body.descripcion, req.body.prioridad);
//     res.status(201).json(t);
//   });
