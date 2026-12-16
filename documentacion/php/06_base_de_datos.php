<?php
// =====================================================================
// 06 - BASE DE DATOS CON PDO (SQL)
// PDO es la forma estándar de conectarse a bases en PHP (como JDBC en Java).
// Acá usamos SQLite en memoria para no instalar nada.
// Si falla: habilitar "extension=pdo_sqlite" en php.ini (en XAMPP ya viene).
// Ejecutar:  php 06_base_de_datos.php
// =====================================================================
declare(strict_types=1);

// ---------------------------------------------------------------------
// 1. CONEXIÓN
// ---------------------------------------------------------------------
$pdo = new PDO("sqlite::memory:");           // SQLite en memoria
// $pdo = new PDO("sqlite:" . __DIR__ . "/app.db");  // SQLite en archivo
// MySQL (lo más común en producción):
// $pdo = new PDO("mysql:host=localhost;dbname=unq;charset=utf8mb4", "usuario", "clave");
// PostgreSQL:
// $pdo = new PDO("pgsql:host=localhost;dbname=unq", "usuario", "clave");

// Configuración recomendada SIEMPRE:
$pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);           // errores -> excepciones
$pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);      // filas como array asociativo

// ---------------------------------------------------------------------
// 2. CREAR TABLAS (exec: para sentencias sin parámetros ni resultados)
// ---------------------------------------------------------------------
$pdo->exec("
    CREATE TABLE carreras (
        id     INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL UNIQUE
    )
");
$pdo->exec("
    CREATE TABLE alumnos (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre     TEXT NOT NULL,
        email      TEXT UNIQUE,
        nota       INTEGER CHECK (nota BETWEEN 1 AND 10),
        carrera_id INTEGER REFERENCES carreras(id)
    )
");

// ---------------------------------------------------------------------
// 3. INSERT con consultas PREPARADAS (evitan inyección SQL)
// ---------------------------------------------------------------------
// NUNCA hacer: "INSERT ... VALUES ('$nombre')"  <- inyección SQL
$stmt = $pdo->prepare("INSERT INTO carreras (nombre) VALUES (:nombre)");
foreach (["Informática", "Música", "Biotecnología"] as $c) {
    $stmt->execute(["nombre" => $c]);       // se reutiliza el mismo statement
}

// Placeholders posicionales con ?
$stmt = $pdo->prepare("INSERT INTO alumnos (nombre, email, nota, carrera_id) VALUES (?, ?, ?, ?)");
$stmt->execute(["Ana",   "ana@unq.edu.ar",   8, 1]);
$stmt->execute(["Luis",  "luis@unq.edu.ar",  5, 2]);
$stmt->execute(["Sofía", "sofia@unq.edu.ar", 9, 1]);
$stmt->execute(["Pedro", "pedro@unq.edu.ar", 3, 1]);

echo "Último id insertado: " . $pdo->lastInsertId() . "\n";

// ---------------------------------------------------------------------
// 4. SELECT
// ---------------------------------------------------------------------
// Varias filas
$stmt = $pdo->prepare("SELECT nombre, nota FROM alumnos WHERE nota >= :min ORDER BY nota DESC");
$stmt->execute(["min" => 4]);
$aprobados = $stmt->fetchAll();                 // array de arrays
foreach ($aprobados as $fila) {
    echo "{$fila['nombre']}: {$fila['nota']}\n";
}

// Una sola fila
$stmt = $pdo->prepare("SELECT * FROM alumnos WHERE email = ?");
$stmt->execute(["ana@unq.edu.ar"]);
$ana = $stmt->fetch();                          // array o false si no hay
print_r($ana);

// Un solo valor
$total = $pdo->query("SELECT COUNT(*) FROM alumnos")->fetchColumn();
echo "Total alumnos: $total\n";

// Recorrer fila por fila (para resultados grandes)
$stmt = $pdo->query("SELECT nombre FROM alumnos");
while ($fila = $stmt->fetch()) {
    echo "- {$fila['nombre']}\n";
}

// ---------------------------------------------------------------------
// 5. JOIN y GROUP BY (lo que más toman en pruebas)
// ---------------------------------------------------------------------
$sql = "
    SELECT c.nombre AS carrera,
           COUNT(a.id)          AS cantidad,
           ROUND(AVG(a.nota),2) AS promedio
    FROM carreras c
    LEFT JOIN alumnos a ON a.carrera_id = c.id
    GROUP BY c.id, c.nombre
    ORDER BY cantidad DESC
";
foreach ($pdo->query($sql) as $fila) {
    echo "{$fila['carrera']}: {$fila['cantidad']} alumnos, promedio {$fila['promedio']}\n";
}
// LEFT JOIN: Biotecnología aparece con 0 aunque no tenga alumnos.
// Con INNER JOIN no aparecería.

// HAVING: filtrar después de agrupar
$sql = "SELECT carrera_id, COUNT(*) AS cant FROM alumnos GROUP BY carrera_id HAVING COUNT(*) > 1";
print_r($pdo->query($sql)->fetchAll());

// Subconsulta: alumnos con nota mayor al promedio general
$sql = "SELECT nombre, nota FROM alumnos WHERE nota > (SELECT AVG(nota) FROM alumnos)";
print_r($pdo->query($sql)->fetchAll());

// ---------------------------------------------------------------------
// 6. UPDATE y DELETE (rowCount = filas afectadas)
// ---------------------------------------------------------------------
$stmt = $pdo->prepare("UPDATE alumnos SET nota = :nota WHERE nombre = :nombre");
$stmt->execute(["nota" => 4, "nombre" => "Pedro"]);
echo "Actualizadas: " . $stmt->rowCount() . "\n";

$stmt = $pdo->prepare("DELETE FROM alumnos WHERE id = ?");
$stmt->execute([2]);
echo "Borradas: " . $stmt->rowCount() . "\n";

// ---------------------------------------------------------------------
// 7. TRANSACCIONES (todo o nada)
// ---------------------------------------------------------------------
try {
    $pdo->beginTransaction();
    $pdo->prepare("INSERT INTO alumnos (nombre, email, nota, carrera_id) VALUES (?, ?, ?, ?)")
        ->execute(["Laura", "laura@unq.edu.ar", 7, 1]);
    $pdo->prepare("INSERT INTO alumnos (nombre, email, nota, carrera_id) VALUES (?, ?, ?, ?)")
        ->execute(["Copia", "ana@unq.edu.ar", 7, 1]);   // email duplicado -> falla
    $pdo->commit();
} catch (PDOException $e) {
    $pdo->rollBack();   // se deshace TAMBIÉN el insert de Laura
    echo "Transacción cancelada: " . $e->getMessage() . "\n";
}
echo "Alumnos: " . $pdo->query("SELECT COUNT(*) FROM alumnos")->fetchColumn() . "\n";

// ---------------------------------------------------------------------
// 8. Traer filas directamente como OBJETOS
// ---------------------------------------------------------------------
class AlumnoDTO {
    public int $id;
    public string $nombre;
    public ?string $email;
    public int $nota;
    public int $carrera_id;
}
$stmt = $pdo->query("SELECT * FROM alumnos");
$objetos = $stmt->fetchAll(PDO::FETCH_CLASS, AlumnoDTO::class);
echo $objetos[0]->nombre . " tiene " . $objetos[0]->nota . "\n";
// La forma más prolija (modelo + DAO) está en 07_objetos_y_bd.php
