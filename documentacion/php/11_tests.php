<?php
// =====================================================================
// 11 - TESTS EN PHP
// En proyectos reales se usa PHPUnit (se instala con Composer).
// Acá armamos un mini "framework" para entender la idea sin instalar nada,
// y abajo está cómo se escribe lo mismo con PHPUnit.
// Ejecutar:  php 11_tests.php
// =====================================================================
declare(strict_types=1);

// ---------------------------------------------------------------------
// Código a testear
// ---------------------------------------------------------------------
function promedioAprobados(array $alumnos, string $carrera): float {
    $notas = [];
    foreach ($alumnos as $a) {
        if ($a["carrera"] === $carrera && $a["nota"] >= 4) $notas[] = $a["nota"];
    }
    return count($notas) ? array_sum($notas) / count($notas) : 0.0;
}

class Ticket {
    private string $estado = "abierto";
    public function tomar(): void {
        if ($this->estado !== "abierto") throw new LogicException("No está abierto");
        $this->estado = "en_curso";
    }
    public function cerrar(): void {
        if ($this->estado !== "en_curso") throw new LogicException("No está en curso");
        $this->estado = "cerrado";
    }
    public function estado(): string { return $this->estado; }
}

// ---------------------------------------------------------------------
// Mini framework de tests
// ---------------------------------------------------------------------
$resultados = ["ok" => 0, "fallas" => 0];

function test(string $nombre, callable $f): void {
    global $resultados;
    try {
        $f();
        $resultados["ok"]++;
        echo "  [OK]    $nombre\n";
    } catch (Throwable $e) {
        $resultados["fallas"]++;
        echo "  [FALLA] $nombre -> {$e->getMessage()}\n";
    }
}

function assertEquals(mixed $esperado, mixed $actual): void {
    if ($esperado != $actual) {
        throw new Exception("se esperaba " . var_export($esperado, true) . " pero fue " . var_export($actual, true));
    }
}

function assertThrows(string $claseExcepcion, callable $f): void {
    try {
        $f();
    } catch (Throwable $e) {
        if ($e instanceof $claseExcepcion) return;
        throw new Exception("lanzó " . get_class($e) . " en vez de $claseExcepcion");
    }
    throw new Exception("no lanzó $claseExcepcion");
}

// ---------------------------------------------------------------------
// Tests: patrón AAA (Arrange - Act - Assert = Preparar, Ejecutar, Verificar)
// ---------------------------------------------------------------------
echo "promedioAprobados:\n";

$alumnos = [
    ["carrera" => "Informática", "nota" => 8],
    ["carrera" => "Música",      "nota" => 5],
    ["carrera" => "Informática", "nota" => 9],
    ["carrera" => "Informática", "nota" => 3],
];

test("promedia solo los aprobados de la carrera", function () use ($alumnos) {
    $resultado = promedioAprobados($alumnos, "Informática");   // Act
    assertEquals(8.5, $resultado);                            // Assert
});

test("devuelve 0 si la carrera no existe", function () use ($alumnos) {
    assertEquals(0, promedioAprobados($alumnos, "Medicina"));
});

test("devuelve 0 con lista vacía (caso borde)", function () {
    assertEquals(0, promedioAprobados([], "Informática"));
});

test("un 4 cuenta como aprobado (valor límite)", function () {
    assertEquals(4, promedioAprobados([["carrera" => "X", "nota" => 4]], "X"));
});

echo "Ticket:\n";

test("un ticket nuevo está abierto", function () {
    assertEquals("abierto", (new Ticket())->estado());
});

test("tomar y cerrar lo deja cerrado", function () {
    $t = new Ticket();
    $t->tomar();
    $t->cerrar();
    assertEquals("cerrado", $t->estado());
});

test("no se puede cerrar un ticket abierto", function () {
    assertThrows(LogicException::class, fn() => (new Ticket())->cerrar());
});

echo "\nResultado: {$resultados['ok']} OK, {$resultados['fallas']} fallas\n";

// ---------------------------------------------------------------------
// LO MISMO CON PHPUnit (cómo se hace en un proyecto real)
// ---------------------------------------------------------------------
// Instalar:   composer require --dev phpunit/phpunit
// Archivo:    tests/TicketTest.php
// Correr:     vendor/bin/phpunit tests
//
// use PHPUnit\Framework\TestCase;
//
// class TicketTest extends TestCase {
//     private Ticket $ticket;
//
//     protected function setUp(): void {          // se ejecuta antes de cada test
//         $this->ticket = new Ticket();
//     }
//
//     public function testTicketNuevoEstaAbierto(): void {
//         $this->assertEquals("abierto", $this->ticket->estado());
//     }
//
//     public function testNoSePuedeCerrarUnTicketAbierto(): void {
//         $this->expectException(LogicException::class);
//         $this->ticket->cerrar();
//     }
// }
//
// QUÉ TESTEAR: caso normal, casos borde (vacío, 0, null, límites), errores esperados.
// Tipos: unitarios (una clase sola), de integración (con BD real), end-to-end (toda la app).
// Para testear un servicio sin BD: pasarle un repositorio FALSO en memoria (mock/stub),
// por eso conviene que dependa de una interfaz (ver 07_objetos_y_bd.php).
