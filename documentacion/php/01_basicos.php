<?php
// =====================================================================
// 01 - BÁSICOS DE PHP
// Variables y tipos, strings, condicionales, iteración y arrays.
// Ejecutar:  php 01_basicos.php
// =====================================================================

// ---------------------------------------------------------------------
// 1. VARIABLES Y TIPOS
// ---------------------------------------------------------------------
// Toda variable empieza con $. PHP es de tipado dinámico.
$entero   = 42;          // int
$decimal  = 3.14;        // float
$texto    = "Hola";      // string
$booleano = true;        // bool
$nada     = null;        // null

// var_dump muestra tipo y valor (muy útil para depurar)
var_dump($entero, $decimal, $texto, $booleano, $nada);

// gettype devuelve el tipo como string
echo gettype($decimal) . "\n";          // double

// Constantes (sin $)
const IVA = 0.21;
define("PAIS", "Argentina");
echo IVA . " " . PAIS . "\n";

// Conversión de tipos (casting)
$numero = (int) "25";        // 25
$precio = (float) "19.99";   // 19.99
$cadena = (string) 100;      // "100"
echo intval("7 manzanas") . "\n";   // 7

// Comparación: == compara valor, === compara valor Y tipo (usar === siempre)
var_dump(0 == "0");     // true
var_dump(0 === "0");    // false

// Operador null coalescing: valor por defecto si es null o no existe
$usuario = null;
echo ($usuario ?? "invitado") . "\n";   // invitado

// ---------------------------------------------------------------------
// 2. STRINGS
// ---------------------------------------------------------------------
$nombre = "Ana";

// Concatenar con PUNTO (no con +)
echo "Hola " . $nombre . "\n";

// Comillas dobles interpolan variables, simples NO
echo "Hola $nombre\n";            // Hola Ana
echo 'Hola $nombre' . "\n";       // Hola $nombre
echo "Hola {$nombre}!\n";         // llaves para expresiones más claras

// Funciones de strings más usadas
$frase = "  Universidad Nacional de Quilmes  ";
echo strlen($frase) . "\n";                    // largo
echo trim($frase) . "\n";                      // quita espacios de los bordes
echo strtoupper($frase) . "\n";                // MAYÚSCULAS
echo strtolower($frase) . "\n";                // minúsculas
echo str_replace("Quilmes", "UNQ", $frase) . "\n";
echo substr("Programador", 0, 8) . "\n";       // Programa
echo strpos("Hola mundo", "mundo") . "\n";     // 5 (posición) o false
var_dump(str_contains("Hola mundo", "mundo")); // true (PHP 8+)

// Dividir y unir
$partes = explode(",", "php,js,python");       // string -> array
echo implode(" | ", $partes) . "\n";           // array -> string

// Formatear
printf("Nota: %d, promedio: %.2f, alumno: %s\n", 8, 7.456, "Ana");
echo sprintf("%05d", 42) . "\n";               // 00042
echo number_format(1234567.891, 2, ',', '.') . "\n";  // 1.234.567,89

// ---------------------------------------------------------------------
// 3. CONDICIONALES
// ---------------------------------------------------------------------
$nota = 7;

if ($nota >= 7) {
    echo "Promocionado\n";
} elseif ($nota >= 4) {
    echo "Aprobado\n";
} else {
    echo "Desaprobado\n";
}

// Operadores lógicos: && (y), || (o), ! (no)
if ($nota >= 4 && $nota <= 10) {
    echo "Nota válida y aprobada\n";
}

// Ternario
$estado = $nota >= 4 ? "aprobado" : "desaprobado";
echo $estado . "\n";

// switch (compara con ==)
$dia = "lunes";
switch ($dia) {
    case "sabado":
    case "domingo":
        echo "Fin de semana\n";
        break;
    default:
        echo "Día hábil\n";
}

// match (PHP 8): compara con ===, devuelve un valor, no necesita break
$prioridad = 2;
$texto = match ($prioridad) {
    1 => "alta",
    2 => "media",
    3 => "baja",
    default => "desconocida",
};
echo $texto . "\n";

// ---------------------------------------------------------------------
// 4. ITERACIÓN
// ---------------------------------------------------------------------
// for clásico
for ($i = 0; $i < 3; $i++) {
    echo "for: $i\n";
}

// while
$contador = 0;
while ($contador < 3) {
    echo "while: $contador\n";
    $contador++;
}

// do-while (se ejecuta al menos una vez)
$x = 10;
do {
    echo "do-while: $x\n";
} while ($x < 5);

// foreach: LA forma de recorrer arrays en PHP
$lenguajes = ["php", "js", "python"];
foreach ($lenguajes as $lenguaje) {
    echo "foreach: $lenguaje\n";
}
foreach ($lenguajes as $indice => $lenguaje) {
    echo "$indice => $lenguaje\n";
}

// break corta el bucle, continue salta a la siguiente vuelta
for ($i = 0; $i < 10; $i++) {
    if ($i % 2 == 0) continue;   // saltea pares
    if ($i > 7) break;           // corta al pasar 7
    echo "impar: $i\n";
}

// ---------------------------------------------------------------------
// 5. ARRAYS
// ---------------------------------------------------------------------
// Array indexado (lista)
$numeros = [5, 3, 8, 1];
$numeros[] = 10;                 // agrega al final
array_push($numeros, 20);        // también agrega al final
echo count($numeros) . "\n";     // 6
echo $numeros[0] . "\n";         // 5

// Array asociativo (clave => valor), como un diccionario/mapa
$alumno = [
    "nombre"  => "Ana",
    "carrera" => "Informática",
    "nota"    => 8,
];
echo $alumno["nombre"] . "\n";
$alumno["email"] = "ana@unq.edu.ar";       // agregar clave
unset($alumno["email"]);                   // borrar clave
var_dump(isset($alumno["nota"]));          // ¿existe la clave? true
var_dump(array_key_exists("dni", $alumno)); // false

foreach ($alumno as $clave => $valor) {
    echo "$clave: $valor\n";
}

// Array de arrays (lo que devuelve una consulta a la base)
$alumnos = [
    ["nombre" => "Ana",   "nota" => 8],
    ["nombre" => "Luis",  "nota" => 3],
    ["nombre" => "Sofía", "nota" => 9],
];

// Funciones clave
print_r(array_keys($alumno));
print_r(array_values($alumno));
var_dump(in_array(8, $numeros));            // ¿contiene el valor?
echo array_search(8, $numeros) . "\n";      // índice del valor
echo array_sum([1, 2, 3]) . "\n";           // 6
echo max($numeros) . " " . min($numeros) . "\n";

// Ordenar (modifican el array original)
sort($numeros);                   // ascendente
rsort($numeros);                  // descendente
usort($alumnos, fn($a, $b) => $b["nota"] <=> $a["nota"]);  // por nota desc
print_r($alumnos);

// map / filter / reduce (programación funcional)
$dobles    = array_map(fn($n) => $n * 2, [1, 2, 3]);                 // [2,4,6]
$aprobados = array_filter($alumnos, fn($a) => $a["nota"] >= 4);
$total     = array_reduce($alumnos, fn($acc, $a) => $acc + $a["nota"], 0);
$nombres   = array_column($alumnos, "nombre");                       // ["Sofía","Ana","Luis"]
print_r($dobles);
print_r(array_values($aprobados));   // array_values reindexa 0,1,2...
echo "Total notas: $total\n";
print_r($nombres);

// Otras útiles
print_r(array_slice([1, 2, 3, 4, 5], 1, 3));   // [2,3,4]
print_r(array_merge([1, 2], [3, 4]));          // [1,2,3,4]
print_r(array_unique([1, 1, 2, 2, 3]));        // [1,2,3]
print_r(array_reverse([1, 2, 3]));

// Desestructurar
[$primero, $segundo] = [10, 20];
echo "$primero $segundo\n";
