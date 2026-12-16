<?php
// =====================================================================
// 03 - FUNCIONES EN PHP
// Ejecutar:  php 03_funciones.php
// =====================================================================
declare(strict_types=1);   // hace que PHP respete los tipos declarados

// ---------------------------------------------------------------------
// 1. Función básica con tipos (parámetros y retorno)
// ---------------------------------------------------------------------
function sumar(int $a, int $b): int {
    return $a + $b;
}
echo sumar(2, 3) . "\n";

// ---------------------------------------------------------------------
// 2. Parámetros por defecto y nullable (?tipo acepta null)
// ---------------------------------------------------------------------
function saludar(string $nombre = "invitado", ?string $titulo = null): string {
    return $titulo ? "Hola $titulo $nombre" : "Hola $nombre";
}
echo saludar() . "\n";
echo saludar("Pérez", "Dr.") . "\n";

// Argumentos con nombre (PHP 8): no importa el orden
echo saludar(titulo: "Lic.", nombre: "Gómez") . "\n";

// ---------------------------------------------------------------------
// 3. void (no devuelve nada) y tipos unión
// ---------------------------------------------------------------------
function mostrar(int|string $valor): void {
    echo "Valor: $valor\n";
}
mostrar(5);
mostrar("cinco");

// ---------------------------------------------------------------------
// 4. Cantidad variable de argumentos (...)
// ---------------------------------------------------------------------
function promedio(float ...$numeros): float {
    if (count($numeros) === 0) return 0;
    return array_sum($numeros) / count($numeros);
}
echo promedio(8, 9, 10) . "\n";
echo promedio(...[4, 6]) . "\n";   // "spread": expandir un array

// ---------------------------------------------------------------------
// 5. Por valor vs por referencia (&)
// ---------------------------------------------------------------------
function incrementarCopia(int $n): void { $n++; }
function incrementarReferencia(int &$n): void { $n++; }

$x = 1;
incrementarCopia($x);
echo $x . "\n";          // 1 (no cambió)
incrementarReferencia($x);
echo $x . "\n";          // 2 (cambió)
// Ojo: los arrays se pasan por copia; los OBJETOS se comportan como referencia.

// ---------------------------------------------------------------------
// 6. Devolver varios valores (con array y desestructurar)
// ---------------------------------------------------------------------
function minMax(array $nums): array {
    return [min($nums), max($nums)];
}
[$menor, $mayor] = minMax([4, 9, 1]);
echo "$menor $mayor\n";

// ---------------------------------------------------------------------
// 7. Funciones anónimas, arrow functions y closures
// ---------------------------------------------------------------------
$cuadrado = function (int $n): int {
    return $n * $n;
};
echo $cuadrado(4) . "\n";

// Arrow function (PHP 7.4+): una sola expresión, captura variables solas
$factor = 3;
$multiplicar = fn(int $n): int => $n * $factor;
echo $multiplicar(5) . "\n";

// Función anónima común: hay que capturar con "use"
$sumarFactor = function (int $n) use ($factor): int {
    return $n + $factor;
};
echo $sumarFactor(10) . "\n";

// Funciones como parámetro (callbacks)
function aplicarATodos(array $lista, callable $f): array {
    $resultado = [];
    foreach ($lista as $item) {
        $resultado[] = $f($item);
    }
    return $resultado;
}
print_r(aplicarATodos([1, 2, 3], $cuadrado));
print_r(aplicarATodos(["ana", "luis"], 'strtoupper'));  // nombre de función como string

// ---------------------------------------------------------------------
// 8. Recursión
// ---------------------------------------------------------------------
function factorial(int $n): int {
    if ($n <= 1) return 1;            // caso base
    return $n * factorial($n - 1);    // caso recursivo
}
echo factorial(5) . "\n";             // 120

function fibonacci(int $n): int {
    return $n < 2 ? $n : fibonacci($n - 1) + fibonacci($n - 2);
}
echo fibonacci(10) . "\n";            // 55

// ---------------------------------------------------------------------
// 9. Variables estáticas (recuerdan su valor entre llamadas)
// ---------------------------------------------------------------------
function contador(): int {
    static $cuenta = 0;
    return ++$cuenta;
}
contador(); contador();
echo contador() . "\n";   // 3

// ---------------------------------------------------------------------
// 10. Ejemplo integrador: el ejercicio del promedio de aprobados
// ---------------------------------------------------------------------
function promedioAprobados(array $alumnos, string $carrera): float {
    $aprobados = array_filter(
        $alumnos,
        fn($a) => $a["carrera"] === $carrera && $a["nota"] >= 4
    );
    if (count($aprobados) === 0) return 0;
    return array_sum(array_column($aprobados, "nota")) / count($aprobados);
}

$alumnos = [
    ["nombre" => "Ana",   "carrera" => "Informática", "nota" => 8],
    ["nombre" => "Luis",  "carrera" => "Música",      "nota" => 5],
    ["nombre" => "Sofía", "carrera" => "Informática", "nota" => 9],
    ["nombre" => "Pedro", "carrera" => "Informática", "nota" => 3],
];
echo promedioAprobados($alumnos, "Informática") . "\n";   // 8.5
echo promedioAprobados($alumnos, "Medicina") . "\n";      // 0
