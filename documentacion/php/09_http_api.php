<?php
// =====================================================================
// 09 - HTTP Y API REST EN PHP PURO
//
// Ejecutar (servidor embebido de PHP):
//     php -S localhost:8000 09_http_api.php
// Probar en otra terminal (PowerShell: usar curl.exe en vez de curl):
//     curl http://localhost:8000/tickets
//     curl http://localhost:8000/tickets/1
//     curl -X POST http://localhost:8000/tickets -H "Content-Type: application/json" -d "{\"titulo\":\"No anda el wifi\",\"prioridad\":1}"
//     curl -X PUT http://localhost:8000/tickets/1 -H "Content-Type: application/json" -d "{\"estado\":\"cerrado\"}"
//     curl -X DELETE http://localhost:8000/tickets/1
//
// CONCEPTOS HTTP:
//   Métodos:  GET (leer) · POST (crear) · PUT/PATCH (modificar) · DELETE (borrar)
//   Códigos:  200 OK · 201 Created · 204 No Content
//             400 Bad Request · 401 No autenticado · 403 Prohibido · 404 Not Found
//             422 Datos inválidos · 500 Error del servidor
//   REST:     recursos con sustantivos en plural: /tickets, /tickets/{id}
//   Stateless: cada request trae todo lo necesario (no depende de la anterior).
//
// Variables globales de PHP para HTTP:
//   $_SERVER['REQUEST_METHOD']  método
//   $_SERVER['REQUEST_URI']     ruta + query string
//   $_GET                        parámetros de la URL (?estado=abierto)
//   $_POST                       datos de un <form> HTML (no JSON)
//   file_get_contents('php://input')  body crudo (para JSON)
//   $_SESSION                    sesión del usuario (session_start())
//   $_COOKIE, $_FILES            cookies y archivos subidos
// =====================================================================
declare(strict_types=1);

// ---------------------------------------------------------------------
// Base de datos (archivo SQLite en la carpeta temporal)
// ---------------------------------------------------------------------
function db(): PDO {
    static $pdo = null;
    if ($pdo === null) {
        $pdo = new PDO("sqlite:" . sys_get_temp_dir() . "/tickets_demo.db");
        $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
        $pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);
        $pdo->exec("CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            prioridad INTEGER NOT NULL DEFAULT 3,
            estado TEXT NOT NULL DEFAULT 'abierto'
        )");
    }
    return $pdo;
}

// ---------------------------------------------------------------------
// Helpers de respuesta
// ---------------------------------------------------------------------
function responder(int $codigo, mixed $datos = null): never {
    http_response_code($codigo);
    header("Content-Type: application/json; charset=utf-8");
    header("Access-Control-Allow-Origin: *");   // CORS: permitir que un frontend de otro origen consuma la API
    if ($datos !== null) {
        echo json_encode($datos, JSON_UNESCAPED_UNICODE);
    }
    exit;
}

function leerBodyJson(): array {
    $datos = json_decode(file_get_contents("php://input"), true);
    if (!is_array($datos)) {
        responder(400, ["error" => "El body debe ser JSON válido"]);
    }
    return $datos;
}

function validarTicket(array $d, bool $parcial = false): array {
    $errores = [];
    if (!$parcial || isset($d["titulo"])) {
        if (!isset($d["titulo"]) || trim((string)$d["titulo"]) === "") $errores["titulo"] = "Obligatorio";
    }
    if (isset($d["prioridad"]) && !in_array($d["prioridad"], [1, 2, 3], true)) {
        $errores["prioridad"] = "Debe ser 1, 2 o 3";
    }
    if (isset($d["estado"]) && !in_array($d["estado"], ["abierto", "en_curso", "cerrado"], true)) {
        $errores["estado"] = "Estado inválido";
    }
    return $errores;
}

// ---------------------------------------------------------------------
// ROUTER: según método + ruta, decide qué hacer
// ---------------------------------------------------------------------
$metodo = $_SERVER["REQUEST_METHOD"];
$ruta   = parse_url($_SERVER["REQUEST_URI"], PHP_URL_PATH);   // sin ?query
$partes = array_values(array_filter(explode("/", $ruta)));    // "/tickets/5" -> ["tickets","5"]

if ($metodo === "OPTIONS") {       // preflight de CORS
    header("Access-Control-Allow-Methods: GET, POST, PUT, DELETE");
    header("Access-Control-Allow-Headers: Content-Type");
    responder(204);
}

try {
    if (($partes[0] ?? "") !== "tickets") {
        responder(404, ["error" => "Ruta no encontrada"]);
    }
    $id = isset($partes[1]) ? (int)$partes[1] : null;

    switch (true) {
        // GET /tickets  (con filtro opcional ?estado=abierto)
        case $metodo === "GET" && $id === null:
            if (isset($_GET["estado"])) {
                $stmt = db()->prepare("SELECT * FROM tickets WHERE estado = ? ORDER BY prioridad");
                $stmt->execute([$_GET["estado"]]);
            } else {
                $stmt = db()->query("SELECT * FROM tickets ORDER BY prioridad");
            }
            responder(200, $stmt->fetchAll());

        // GET /tickets/{id}
        case $metodo === "GET":
            $stmt = db()->prepare("SELECT * FROM tickets WHERE id = ?");
            $stmt->execute([$id]);
            $ticket = $stmt->fetch();
            $ticket ? responder(200, $ticket) : responder(404, ["error" => "No existe"]);

        // POST /tickets
        case $metodo === "POST" && $id === null:
            $d = leerBodyJson();
            if ($errores = validarTicket($d)) responder(422, ["errores" => $errores]);
            $stmt = db()->prepare("INSERT INTO tickets (titulo, prioridad) VALUES (?, ?)");
            $stmt->execute([trim($d["titulo"]), $d["prioridad"] ?? 3]);
            responder(201, ["id" => (int)db()->lastInsertId()] + $d);

        // PUT /tickets/{id}  (actualización parcial de campos enviados)
        case $metodo === "PUT" && $id !== null:
            $d = leerBodyJson();
            if ($errores = validarTicket($d, parcial: true)) responder(422, ["errores" => $errores]);
            $campos = array_intersect_key($d, array_flip(["titulo", "prioridad", "estado"]));
            if (!$campos) responder(400, ["error" => "Nada para actualizar"]);
            $set = implode(", ", array_map(fn($c) => "$c = :$c", array_keys($campos)));
            $stmt = db()->prepare("UPDATE tickets SET $set WHERE id = :id");   // los nombres de columna vienen de la lista blanca
            $stmt->execute($campos + ["id" => $id]);
            $stmt->rowCount() ? responder(200, ["ok" => true]) : responder(404, ["error" => "No existe"]);

        // DELETE /tickets/{id}
        case $metodo === "DELETE" && $id !== null:
            $stmt = db()->prepare("DELETE FROM tickets WHERE id = ?");
            $stmt->execute([$id]);
            $stmt->rowCount() ? responder(204) : responder(404, ["error" => "No existe"]);

        default:
            responder(405, ["error" => "Método no permitido"]);
    }
} catch (PDOException $e) {
    error_log($e->getMessage());               // detalle al log del servidor
    responder(500, ["error" => "Error interno"]);  // mensaje genérico al cliente
}

// ---------------------------------------------------------------------
// EXTRA: formulario HTML clásico (sin JS) se leería así:
//   <form method="POST" action="/guardar.php">
//     <input name="titulo"> <button>Enviar</button>
//   </form>
//   En guardar.php:  $titulo = $_POST['titulo'] ?? '';
//   Y para mostrar datos en HTML SIEMPRE escapar:
//   echo htmlspecialchars($titulo, ENT_QUOTES, 'UTF-8');
// En frameworks (Laravel) todo esto (router, validación, JSON) viene resuelto:
//   Route::get('/tickets', [TicketController::class, 'index']);
// ---------------------------------------------------------------------
