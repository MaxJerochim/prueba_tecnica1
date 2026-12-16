<?php
// =====================================================================
// 08 - JSON EN PHP
// JSON es el formato con el que se comunican las APIs y los frontends.
// Ejecutar:  php 08_json.php
// =====================================================================
declare(strict_types=1);

// ---------------------------------------------------------------------
// 1. PHP -> JSON  (json_encode)
// ---------------------------------------------------------------------
$alumno = [
    "nombre"  => "Sofía",
    "edad"    => 22,
    "activo"  => true,
    "materias"=> ["Objetos 1", "Bases de Datos"],
    "tutor"   => null,
];
echo json_encode($alumno) . "\n";
// {"nombre":"Sofía",...}   <- acentos escapados

// Flags útiles
echo json_encode($alumno, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "\n";

// Array indexado -> JSON array.  Array asociativo -> JSON objeto
echo json_encode([1, 2, 3]) . "\n";            // [1,2,3]
echo json_encode(["a" => 1]) . "\n";           // {"a":1}
echo json_encode([]) . "\n";                   // []   (ojo: array vacío)
echo json_encode(new stdClass()) . "\n";       // {}   (objeto vacío)

// ---------------------------------------------------------------------
// 2. JSON -> PHP  (json_decode)
// ---------------------------------------------------------------------
$json = '{"id": 7, "titulo": "No anda el wifi", "tags": ["red", "urgente"]}';

$comoArray = json_decode($json, true);     // true -> array asociativo (lo más cómodo)
echo $comoArray["titulo"] . "\n";
echo $comoArray["tags"][1] . "\n";

$comoObjeto = json_decode($json);          // sin true -> stdClass
echo $comoObjeto->titulo . "\n";

// ---------------------------------------------------------------------
// 3. Manejo de errores
// ---------------------------------------------------------------------
$malo = '{"id": 7, "titulo": }';
var_dump(json_decode($malo, true));        // NULL
echo json_last_error_msg() . "\n";         // Syntax error

// Mejor: que lance excepción
try {
    json_decode($malo, true, 512, JSON_THROW_ON_ERROR);
} catch (JsonException $e) {
    echo "JSON inválido: " . $e->getMessage() . "\n";
}

// ---------------------------------------------------------------------
// 4. Objetos propios -> JSON (JsonSerializable)
// ---------------------------------------------------------------------
class Ticket implements JsonSerializable {
    private string $secretoInterno = "no exponer";

    public function __construct(private int $id, private string $titulo, private string $estado) {}

    // Define EXACTAMENTE qué se manda al exterior
    public function jsonSerialize(): array {
        return ["id" => $this->id, "titulo" => $this->titulo, "estado" => $this->estado];
    }

    // JSON -> objeto (validando)
    public static function desdeJson(string $json): Ticket {
        $d = json_decode($json, true, 512, JSON_THROW_ON_ERROR);
        foreach (["id", "titulo", "estado"] as $campo) {
            if (!isset($d[$campo])) throw new InvalidArgumentException("Falta '$campo'");
        }
        return new Ticket((int)$d["id"], $d["titulo"], $d["estado"]);
    }
}

$tickets = [new Ticket(1, "Impresora", "abierto"), new Ticket(2, "Wifi", "cerrado")];
echo json_encode($tickets, JSON_UNESCAPED_UNICODE) . "\n";

$t = Ticket::desdeJson('{"id": 3, "titulo": "SIU", "estado": "en_curso"}');
echo json_encode($t) . "\n";

// ---------------------------------------------------------------------
// 5. Leer y escribir archivos JSON
// ---------------------------------------------------------------------
$archivo = sys_get_temp_dir() . "/config.json";
file_put_contents($archivo, json_encode(["debug" => true, "version" => "1.0"], JSON_PRETTY_PRINT));
$config = json_decode(file_get_contents($archivo), true);
echo "Versión: {$config['version']}\n";
unlink($archivo);

// ---------------------------------------------------------------------
// 6. En una API (ver 09_http_api.php)
// ---------------------------------------------------------------------
// Responder:
//   header('Content-Type: application/json; charset=utf-8');
//   http_response_code(200);
//   echo json_encode($datos);
// Leer el body que manda el frontend (fetch con JSON):
//   $datos = json_decode(file_get_contents('php://input'), true);
