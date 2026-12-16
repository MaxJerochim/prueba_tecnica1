// =====================================================================
// 10 - VALIDACIÓN Y SEGURIDAD EN JAVASCRIPT / NODE
// Ejecutar:  node 10_validacion_seguridad.js   (Node 22.13+)
// =====================================================================
const crypto = require("node:crypto");
const { DatabaseSync } = require("node:sqlite");

// REGLA DE ORO: la validación en el navegador es para la comodidad del usuario;
// la que PROTEGE es la del servidor (el usuario puede saltear el JS del navegador).

// ---------------------------------------------------------------------
// 1. VALIDAR ENTRADAS
// ---------------------------------------------------------------------
const entrada = { email: " ana@unq.edu.ar ", edad: "22", web: "https://unq.edu.ar", prioridad: 5, nombre: "" };

function validarAlumno(d) {
  const errores = {};
  const email = String(d.email ?? "").trim();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) errores.email = "Email inválido";

  const edad = Number(d.edad);
  if (!Number.isInteger(edad) || edad < 17 || edad > 99) errores.edad = "Edad entre 17 y 99";

  try { new URL(d.web); } catch { errores.web = "URL inválida"; }

  if (![1, 2, 3].includes(d.prioridad)) errores.prioridad = "Prioridad 1, 2 o 3";   // lista blanca

  if (typeof d.nombre !== "string" || !d.nombre.trim()) errores.nombre = "Obligatorio";
  else if (d.nombre.length > 100) errores.nombre = "Máximo 100 caracteres";

  return errores;
}
console.log(validarAlumno(entrada));   // prioridad y nombre
console.log(/^\d{7,8}$/.test("30123456"));   // DNI
// En proyectos reales se usan librerías: zod, joi, express-validator.

// ---------------------------------------------------------------------
// 2. INYECCIÓN SQL -> consultas preparadas
// ---------------------------------------------------------------------
const db = new DatabaseSync(":memory:");
db.exec("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, clave_hash TEXT, rol TEXT)");

const ataque = "' OR '1'='1";
console.log("SQL vulnerable:", `SELECT * FROM usuarios WHERE usuario = '${ataque}'`);   // NUNCA así
console.log("Con preparada:", db.prepare("SELECT * FROM usuarios WHERE usuario = ?").all(ataque).length);   // 0

// Columnas dinámicas (ORDER BY): lista blanca
const pedida = "titulo; DROP TABLE x";
const columna = ["id", "titulo", "prioridad"].includes(pedida) ? pedida : "id";
console.log(`ORDER BY ${columna}`);

// ---------------------------------------------------------------------
// 3. XSS -> no meter texto del usuario como HTML
// ---------------------------------------------------------------------
const comentario = '<img src=x onerror="alert(1)">';
// En el navegador:
//   MAL:   elemento.innerHTML = comentario;     -> ejecuta el código
//   BIEN:  elemento.textContent = comentario;   -> lo muestra como texto
// Si necesitás armar HTML a mano, escapar:
function escaparHtml(s) {
  return String(s)
    .replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;").replaceAll("'", "&#39;");
}
console.log(escaparHtml(comentario));
// Frameworks como React escapan solos (salvo dangerouslySetInnerHTML).

// ---------------------------------------------------------------------
// 4. CONTRASEÑAS -> hash lento con salt (scrypt nativo; en la práctica bcrypt/argon2)
// ---------------------------------------------------------------------
function hashear(clave) {
  const salt = crypto.randomBytes(16).toString("hex");
  const hash = crypto.scryptSync(clave, salt, 64).toString("hex");
  return `${salt}:${hash}`;
}
function verificar(clave, guardado) {
  const [salt, hash] = guardado.split(":");
  const calculado = crypto.scryptSync(clave, salt, 64);
  return crypto.timingSafeEqual(calculado, Buffer.from(hash, "hex"));   // comparación segura
}
db.prepare("INSERT INTO usuarios (usuario, clave_hash, rol) VALUES (?, ?, ?)").run("ana", hashear("MiClave123"), "admin");

function login(usuario, clave) {
  const fila = db.prepare("SELECT clave_hash FROM usuarios WHERE usuario = ?").get(usuario);
  return Boolean(fila) && verificar(clave, fila.clave_hash);   // mismo resultado si no existe o clave mala
}
console.log(login("ana", "MiClave123"), login("ana", "otra"), login("nadie", "x"));
// Con bcrypt (npm install bcrypt):
//   const hash = await bcrypt.hash(clave, 10);
//   const ok = await bcrypt.compare(clave, hash);

// ---------------------------------------------------------------------
// 5. AUTENTICACIÓN EN APIs: token (JWT) o sesión con cookie
// ---------------------------------------------------------------------
// Con Express + JWT (npm install jsonwebtoken):
//   const token = jwt.sign({ id: 1, rol: "admin" }, process.env.JWT_SECRET, { expiresIn: "1h" });
//   // el frontend lo manda en cada request:  Authorization: Bearer <token>
//   function auth(req, res, next) {
//     try {
//       req.usuario = jwt.verify(req.headers.authorization?.split(" ")[1], process.env.JWT_SECRET);
//       next();
//     } catch { res.status(401).json({ error: "No autenticado" }); }
//   }
//   const soloAdmin = (req, res, next) => req.usuario.rol === "admin" ? next() : res.status(403).end();
//   app.delete("/tickets/:id", auth, soloAdmin, borrarTicket);

// ---------------------------------------------------------------------
// 6. Tokens aleatorios seguros (CSRF, reseteo de clave, etc.)
// ---------------------------------------------------------------------
console.log(crypto.randomBytes(32).toString("hex"));   // NO usar Math.random() para seguridad

// ---------------------------------------------------------------------
// 7. Otras buenas prácticas
// ---------------------------------------------------------------------
// - Secretos en variables de entorno: process.env.DB_PASSWORD (archivo .env + .gitignore).
// - No devolver stack traces al cliente; loguearlos.
// - CORS: permitir solo los orígenes necesarios (no "*" si hay cookies/sesión).
// - Helmet (npm install helmet) agrega headers de seguridad en Express.
// - Limitar intentos de login (rate limiting).
// - npm audit para revisar vulnerabilidades en dependencias.
db.close();
