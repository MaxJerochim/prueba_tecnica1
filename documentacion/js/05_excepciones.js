// =====================================================================
// 05 - EXCEPCIONES Y MANEJO DE ERRORES EN JAVASCRIPT
// Ejecutar:  node 05_excepciones.js
// =====================================================================

// ---------------------------------------------------------------------
// 1. try / catch / finally
// ---------------------------------------------------------------------
function dividir(a, b) {
  if (b === 0) throw new RangeError("No se puede dividir por cero");
  return a / b;      // ojo: sin el if, JS devolvería Infinity (no lanza solo)
}

try {
  console.log(dividir(10, 2));
  console.log(dividir(1, 0));
  console.log("Esto no se ejecuta");
} catch (e) {
  console.log("Error:", e.message);
} finally {
  console.log("finally se ejecuta SIEMPRE");
}

// ---------------------------------------------------------------------
// 2. Tipos de error nativos
// ---------------------------------------------------------------------
// Error, TypeError (tipo incorrecto / llamar algo que no es función),
// RangeError (valor fuera de rango), SyntaxError (ej: JSON.parse inválido),
// ReferenceError (variable no definida)
try {
  const x = null;
  x.propiedad;                    // TypeError
} catch (e) {
  console.log(e.name, "-", e.message);
}

try {
  JSON.parse("{malo}");           // SyntaxError
} catch (e) {
  console.log(e.name);
}

// JS tiene UN solo catch: se distingue con instanceof
function procesar(valor) {
  try {
    if (typeof valor !== "number") throw new TypeError(`'${valor}' no es un número`);
    if (valor < 0) throw new RangeError("No se aceptan negativos");
    console.log("Procesado:", valor);
  } catch (e) {
    if (e instanceof TypeError) console.log("Dato inválido:", e.message);
    else if (e instanceof RangeError) console.log("Fuera de rango:", e.message);
    else throw e;                  // lo que no sé manejar, lo relanzo
  }
}
procesar(5);
procesar("abc");
procesar(-3);

// ---------------------------------------------------------------------
// 3. Errores propios
// ---------------------------------------------------------------------
class TicketNoEncontradoError extends Error {
  constructor(id) {
    super(`No existe el ticket #${id}`);
    this.name = "TicketNoEncontradoError";
    this.status = 404;
  }
}
class ValidacionError extends Error {
  constructor(errores) {
    super("Datos inválidos");
    this.name = "ValidacionError";
    this.status = 422;
    this.errores = errores;
  }
}

try {
  throw new TicketNoEncontradoError(99);
} catch (e) {
  console.log(`${e.name}: ${e.message} (status ${e.status})`);
}

// ---------------------------------------------------------------------
// 4. Encadenar la causa (cause)
// ---------------------------------------------------------------------
function guardarEnBase() {
  throw new Error("UNIQUE constraint failed: usuarios.email");
}
function registrarUsuario() {
  try {
    guardarEnBase();
  } catch (e) {
    throw new Error("No se pudo registrar el usuario", { cause: e });
  }
}
try {
  registrarUsuario();
} catch (e) {
  console.log("Usuario ve:", e.message);
  console.log("Log interno:", e.cause.message);
}

// ---------------------------------------------------------------------
// 5. Errores en código ASÍNCRONO
// ---------------------------------------------------------------------
function tareaQueFalla() {
  return new Promise((_, reject) => setTimeout(() => reject(new Error("falló la tarea")), 50));
}

// Con .catch
tareaQueFalla().catch((e) => console.log("[promesa] capturado:", e.message));

// Con async/await + try/catch
async function main() {
  try {
    await tareaQueFalla();
  } catch (e) {
    console.log("[async] capturado:", e.message);
  }
}
main();

// ¡Cuidado! try/catch NO captura errores de un callback que corre después:
try {
  setTimeout(() => {
    try { throw new Error("dentro del timeout"); }
    catch (e) { console.log("[timeout] hay que capturarlo adentro:", e.message); }
  }, 10);
} catch (e) {
  console.log("nunca llega acá");
}

// ---------------------------------------------------------------------
// 6. Convertir errores en respuestas HTTP (patrón de API)
// ---------------------------------------------------------------------
function aRespuestaHttp(e) {
  if (e instanceof ValidacionError) return [422, { errores: e.errores }];
  if (e instanceof TicketNoEncontradoError) return [404, { error: e.message }];
  console.error("[log]", e);                   // loguear el detalle
  return [500, { error: "Error interno" }];    // mensaje genérico al cliente
}
console.log(aRespuestaHttp(new ValidacionError({ titulo: "Obligatorio" })));

// Handlers globales en Node (último recurso, para loguear)
process.on("unhandledRejection", (e) => console.log("Promesa rechazada sin catch:", e.message));
