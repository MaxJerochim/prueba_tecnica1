// =====================================================================
// 09 - HTTP Y API REST EN NODE.JS
// Versión con el módulo "http" nativo (sin instalar nada) para entender
// qué pasa por debajo. Al final: la misma API con Express (lo que se usa).
//
// Ejecutar:   node 09_http_api.js
// Probar (PowerShell: curl.exe):
//   curl http://localhost:3000/tickets
//   curl -X POST http://localhost:3000/tickets -H "Content-Type: application/json" -d "{\"titulo\":\"Wifi\",\"prioridad\":1}"
//   curl -X PUT http://localhost:3000/tickets/1 -H "Content-Type: application/json" -d "{\"estado\":\"cerrado\"}"
//   curl -X DELETE http://localhost:3000/tickets/1
//
// Conceptos HTTP (métodos, códigos, REST): ver encabezado de php/09_http_api.php
// =====================================================================
const http = require("node:http");

// "Base de datos" en memoria para enfocarnos en HTTP
const tickets = [];
let proximoId = 1;

// ---------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------
function responder(res, codigo, datos) {
  res.writeHead(codigo, {
    "Content-Type": "application/json; charset=utf-8",
    "Access-Control-Allow-Origin": "*",          // CORS
  });
  res.end(datos === undefined ? "" : JSON.stringify(datos));
}

// El body llega en partes (stream): hay que juntarlo
function leerBody(req) {
  return new Promise((resolve, reject) => {
    let datos = "";
    req.on("data", (parte) => (datos += parte));
    req.on("end", () => {
      try {
        resolve(datos ? JSON.parse(datos) : {});
      } catch {
        reject(new SyntaxError("JSON inválido"));
      }
    });
  });
}

function validar(d, parcial = false) {
  const errores = {};
  if (!parcial || "titulo" in d) {
    if (typeof d.titulo !== "string" || !d.titulo.trim()) errores.titulo = "Obligatorio";
  }
  if ("prioridad" in d && ![1, 2, 3].includes(d.prioridad)) errores.prioridad = "Debe ser 1, 2 o 3";
  if ("estado" in d && !["abierto", "en_curso", "cerrado"].includes(d.estado)) errores.estado = "Estado inválido";
  return errores;
}

// ---------------------------------------------------------------------
// Servidor + router
// ---------------------------------------------------------------------
const servidor = http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  const partes = url.pathname.split("/").filter(Boolean);   // "/tickets/5" -> ["tickets","5"]
  const id = partes[1] ? Number(partes[1]) : null;

  try {
    if (req.method === "OPTIONS") {
      res.writeHead(204, {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE",
        "Access-Control-Allow-Headers": "Content-Type",
      });
      return res.end();
    }
    if (partes[0] !== "tickets") return responder(res, 404, { error: "Ruta no encontrada" });

    // GET /tickets?estado=abierto
    if (req.method === "GET" && id === null) {
      const estado = url.searchParams.get("estado");
      return responder(res, 200, estado ? tickets.filter((t) => t.estado === estado) : tickets);
    }

    // GET /tickets/:id
    if (req.method === "GET") {
      const t = tickets.find((t) => t.id === id);
      return t ? responder(res, 200, t) : responder(res, 404, { error: "No existe" });
    }

    // POST /tickets
    if (req.method === "POST" && id === null) {
      const d = await leerBody(req);
      const errores = validar(d);
      if (Object.keys(errores).length) return responder(res, 422, { errores });
      const nuevo = { id: proximoId++, titulo: d.titulo.trim(), prioridad: d.prioridad ?? 3, estado: "abierto" };
      tickets.push(nuevo);
      return responder(res, 201, nuevo);
    }

    // PUT /tickets/:id
    if (req.method === "PUT" && id !== null) {
      const t = tickets.find((t) => t.id === id);
      if (!t) return responder(res, 404, { error: "No existe" });
      const d = await leerBody(req);
      const errores = validar(d, true);
      if (Object.keys(errores).length) return responder(res, 422, { errores });
      for (const campo of ["titulo", "prioridad", "estado"]) if (campo in d) t[campo] = d[campo];   // lista blanca
      return responder(res, 200, t);
    }

    // DELETE /tickets/:id
    if (req.method === "DELETE" && id !== null) {
      const i = tickets.findIndex((t) => t.id === id);
      if (i === -1) return responder(res, 404, { error: "No existe" });
      tickets.splice(i, 1);
      return responder(res, 204);
    }

    responder(res, 405, { error: "Método no permitido" });
  } catch (e) {
    if (e instanceof SyntaxError) return responder(res, 400, { error: e.message });
    console.error(e);
    responder(res, 500, { error: "Error interno" });
  }
});

const PUERTO = process.env.PORT || 3000;
servidor.listen(PUERTO, () => console.log(`API escuchando en http://localhost:${PUERTO}`));

// =====================================================================
// LO MISMO CON EXPRESS (npm init -y  &&  npm install express)
// =====================================================================
// const express = require("express");
// const app = express();
// app.use(express.json());                       // parsea el body JSON solo
// app.use(express.static("public"));             // sirve el frontend (HTML/JS)
//
// app.get("/tickets", (req, res) => {
//   const { estado } = req.query;                // ?estado=...
//   res.json(estado ? tickets.filter(t => t.estado === estado) : tickets);
// });
// app.get("/tickets/:id", (req, res) => {
//   const t = tickets.find(t => t.id === Number(req.params.id));
//   t ? res.json(t) : res.status(404).json({ error: "No existe" });
// });
// app.post("/tickets", (req, res) => {
//   const errores = validar(req.body);
//   if (Object.keys(errores).length) return res.status(422).json({ errores });
//   const nuevo = { id: proximoId++, ...req.body, estado: "abierto" };
//   tickets.push(nuevo);
//   res.status(201).json(nuevo);
// });
// app.delete("/tickets/:id", (req, res) => { /* ... */ res.sendStatus(204); });
//
// // Middleware de errores (4 parámetros): atrapa lo que lancen las rutas
// app.use((err, req, res, next) => { console.error(err); res.status(500).json({ error: "Error interno" }); });
// app.listen(3000);
//
// =====================================================================
// FRONTEND: consumir la API desde el navegador
// =====================================================================
// <ul id="lista"></ul>
// <script>
//   async function cargar() {
//     const resp = await fetch("/tickets");
//     const tickets = await resp.json();
//     const ul = document.getElementById("lista");
//     ul.innerHTML = "";
//     for (const t of tickets) {
//       const li = document.createElement("li");
//       li.textContent = `${t.titulo} (${t.estado})`;   // textContent evita XSS
//       ul.appendChild(li);
//     }
//   }
//   cargar();
// </script>
