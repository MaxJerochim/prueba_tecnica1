<?php
// =====================================================================
// 10 - VALIDACIÓN Y SEGURIDAD WEB EN PHP
// Las vulnerabilidades más comunes (OWASP) y cómo evitarlas.
// Ejecutar:  php 10_validacion_seguridad.php
// =====================================================================
declare(strict_types=1);

// REGLA DE ORO: nunca confiar en lo que manda el usuario
// ($_GET, $_POST, body JSON, cookies, headers). Validar en el SERVIDOR
// aunque el frontend ya valide (la validación en JS se saltea fácil).

// ---------------------------------------------------------------------
// 1. VALIDAR DATOS DE ENTRADA
// ---------------------------------------------------------------------
$entrada = [
    "email"     => " ana@unq.edu.ar ",
    "edad"      => "22",
    "web"       => "https://unq.edu.ar",
    "prioridad" => "5",
    "nombre"    => "",
];

$errores = [];

$email = filter_var(trim($entrada["email"]), FILTER_VALIDATE_EMAIL);
if ($email === false) $errores["email"] = "Email inválido";

$edad = filter_var($entrada["edad"], FILTER_VALIDATE_INT, ["options" => ["min_range" => 17, "max_range" => 99]]);
if ($edad === false) $errores["edad"] = "Edad entre 17 y 99";

if (filter_var($entrada["web"], FILTER_VALIDATE_URL) === false) $errores["web"] = "URL inválida";

if (!in_array($entrada["prioridad"], ["1", "2", "3"], true)) $errores["prioridad"] = "Prioridad 1, 2 o 3";   // lista blanca

if (trim($entrada["nombre"]) === "") $errores["nombre"] = "Obligatorio";
elseif (mb_strlen($entrada["nombre"]) > 100) $errores["nombre"] = "Máximo 100 caracteres";

print_r($errores);   // prioridad y nombre fallan

// Validaciones con regex
var_dump(preg_match('/^\d{7,8}$/', "30123456") === 1);          // DNI 7-8 dígitos
var_dump(preg_match('/^[A-Z]{2}-\d{3}$/', "AB-123") === 1);      // formato código

// ---------------------------------------------------------------------
// 2. INYECCIÓN SQL  -> consultas preparadas
// ---------------------------------------------------------------------
$pdo = new PDO("sqlite::memory:");
$pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
$pdo->exec("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, clave_hash TEXT, rol TEXT)");

$ataque = "' OR '1'='1";

// MAL: concatenar -> la consulta pasa a ser  WHERE usuario = '' OR '1'='1'  (trae todo)
$sqlMalo = "SELECT * FROM usuarios WHERE usuario = '$ataque'";
echo "SQL vulnerable: $sqlMalo\n";

// BIEN: el dato viaja separado del SQL, nunca se interpreta como código
$stmt = $pdo->prepare("SELECT * FROM usuarios WHERE usuario = ?");
$stmt->execute([$ataque]);
echo "Filas con consulta preparada: " . count($stmt->fetchAll()) . "\n";   // 0

// Ojo: los placeholders NO sirven para nombres de columnas/tablas
// (ORDER BY ?). Para eso usar lista blanca:
$orden = "titulo; DROP TABLE x";
$permitidas = ["id", "titulo", "prioridad"];
$columna = in_array($orden, $permitidas, true) ? $orden : "id";
echo "ORDER BY $columna\n";

// ---------------------------------------------------------------------
// 3. XSS (Cross-Site Scripting) -> escapar al MOSTRAR en HTML
// ---------------------------------------------------------------------
$comentario = '<script>alert("te robo la sesión")</script>';
// MAL:   echo "<p>$comentario</p>";     -> el navegador ejecuta el script
// BIEN:
echo "<p>" . htmlspecialchars($comentario, ENT_QUOTES, 'UTF-8') . "</p>\n";
// -> &lt;script&gt;... se muestra como texto, no se ejecuta
// Helper típico:
function e(string $s): string { return htmlspecialchars($s, ENT_QUOTES, 'UTF-8'); }

// ---------------------------------------------------------------------
// 4. CONTRASEÑAS -> NUNCA guardarlas en texto plano ni con md5/sha1
// ---------------------------------------------------------------------
$clave = "MiClaveSegura123";
$hash = password_hash($clave, PASSWORD_DEFAULT);   // bcrypt con salt automático
echo "Hash: $hash\n";

$pdo->prepare("INSERT INTO usuarios (usuario, clave_hash, rol) VALUES (?, ?, ?)")
    ->execute(["ana", $hash, "admin"]);

function login(PDO $pdo, string $usuario, string $clave): bool {
    $stmt = $pdo->prepare("SELECT clave_hash FROM usuarios WHERE usuario = ?");
    $stmt->execute([$usuario]);
    $fila = $stmt->fetch(PDO::FETCH_ASSOC);
    // Mismo mensaje si el usuario no existe o la clave es mala (no dar pistas)
    return $fila !== false && password_verify($clave, $fila["clave_hash"]);
}
var_dump(login($pdo, "ana", "MiClaveSegura123"));   // true
var_dump(login($pdo, "ana", "otra"));               // false

// ---------------------------------------------------------------------
// 5. SESIONES Y AUTENTICACIÓN (en una app web; acá solo comentado)
// ---------------------------------------------------------------------
// session_start();
// if (login(...)) {
//     session_regenerate_id(true);           // evita "session fixation"
//     $_SESSION["usuario_id"] = $id;
//     $_SESSION["rol"] = "admin";
// }
// // En páginas protegidas:
// if (!isset($_SESSION["usuario_id"])) { http_response_code(401); exit; }
// // Autorización (además de estar logueado, ¿tiene permiso?):
// if ($_SESSION["rol"] !== "admin") { http_response_code(403); exit; }
// // Logout:
// session_destroy();

// ---------------------------------------------------------------------
// 6. CSRF (Cross-Site Request Forgery) -> token en formularios
// ---------------------------------------------------------------------
// Generar al mostrar el form:
$_SESSION_SIMULADA = [];
$_SESSION_SIMULADA["csrf"] = bin2hex(random_bytes(32));
echo '<input type="hidden" name="csrf" value="' . $_SESSION_SIMULADA["csrf"] . '">' . "\n";
// Verificar al recibir el POST:
$tokenRecibido = $_SESSION_SIMULADA["csrf"];   // simulamos que vino en $_POST["csrf"]
var_dump(hash_equals($_SESSION_SIMULADA["csrf"], $tokenRecibido));   // comparación segura

// ---------------------------------------------------------------------
// 7. OTRAS BUENAS PRÁCTICAS
// ---------------------------------------------------------------------
// - HTTPS siempre en producción.
// - No mostrar errores técnicos al usuario: display_errors=Off en producción, loguear.
// - Credenciales (clave de BD, API keys) en variables de entorno o .env, NUNCA en el repo.
//     $claveBD = getenv("DB_PASSWORD");
// - Subida de archivos: validar tipo y tamaño, renombrar, guardar fuera de la carpeta pública.
// - Principio de menor privilegio: el usuario de BD de la app no debería poder DROP.
// - Mantener dependencias actualizadas (composer update / composer audit).
