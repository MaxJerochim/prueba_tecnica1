<?php
// =====================================================================
// 02 - ESTRUCTURAS DE DATOS EN PHP
// En PHP casi todo se hace con "array", pero también existen clases
// de la SPL (Standard PHP Library) para pilas, colas, etc.
// Ejecutar:  php 02_estructuras.php
// =====================================================================

// ---------------------------------------------------------------------
// 1. DICCIONARIO / MAPA  -> array asociativo
// ---------------------------------------------------------------------
$telefonos = [];
$telefonos["Ana"]  = "1111";
$telefonos["Luis"] = "2222";

if (isset($telefonos["Ana"])) {
    echo "Tel de Ana: {$telefonos['Ana']}\n";
}

// Contar ocurrencias (caso típico de entrevista)
$palabras = ["php", "js", "php", "python", "php"];
$conteo = [];
foreach ($palabras as $p) {
    $conteo[$p] = ($conteo[$p] ?? 0) + 1;
}
print_r($conteo);                               // php=>3, js=>1, python=>1
print_r(array_count_values($palabras));         // lo mismo, ya hecho

// Agrupar (otro clásico)
$alumnos = [
    ["nombre" => "Ana",   "carrera" => "Informática"],
    ["nombre" => "Luis",  "carrera" => "Música"],
    ["nombre" => "Sofía", "carrera" => "Informática"],
];
$porCarrera = [];
foreach ($alumnos as $a) {
    $porCarrera[$a["carrera"]][] = $a["nombre"];
}
print_r($porCarrera);

// ---------------------------------------------------------------------
// 2. PILA (LIFO: último en entrar, primero en salir)
// ---------------------------------------------------------------------
// Con array:
$pila = [];
array_push($pila, "a");
array_push($pila, "b");
array_push($pila, "c");
echo array_pop($pila) . "\n";    // c
echo end($pila) . "\n";          // b (ver el tope sin sacar)

// Con SPL:
$pila2 = new SplStack();
$pila2->push(1);
$pila2->push(2);
echo $pila2->pop() . "\n";       // 2
echo $pila2->top() . "\n";       // 1
echo count($pila2) . "\n";       // 1

// Ejemplo clásico: paréntesis balanceados
function balanceado(string $s): bool {
    $pares = [")" => "(", "]" => "[", "}" => "{"];
    $pila = [];
    foreach (str_split($s) as $c) {
        if (in_array($c, $pares)) {
            $pila[] = $c;
        } elseif (isset($pares[$c])) {
            if (empty($pila) || array_pop($pila) !== $pares[$c]) return false;
        }
    }
    return empty($pila);
}
var_dump(balanceado("{[()]}"));   // true
var_dump(balanceado("([)]"));     // false

// ---------------------------------------------------------------------
// 3. COLA (FIFO: primero en entrar, primero en salir)
// ---------------------------------------------------------------------
// Con array:
$cola = [];
array_push($cola, "ticket1");
array_push($cola, "ticket2");
echo array_shift($cola) . "\n";  // ticket1 (saca del principio)

// Con SPL (más eficiente):
$cola2 = new SplQueue();
$cola2->enqueue("pedido A");
$cola2->enqueue("pedido B");
echo $cola2->dequeue() . "\n";   // pedido A
echo count($cola2) . "\n";       // 1

// Cola de prioridad (mayor prioridad sale primero)
$pq = new SplPriorityQueue();
$pq->insert("ticket baja", 1);
$pq->insert("ticket urgente", 10);
$pq->insert("ticket media", 5);
while (!$pq->isEmpty()) {
    echo $pq->extract() . "\n";  // urgente, media, baja
}

// ---------------------------------------------------------------------
// 4. CONJUNTO (SET: sin repetidos)
// ---------------------------------------------------------------------
// PHP no tiene Set nativo. Opciones:
$set = array_unique([3, 1, 3, 2, 1]);
print_r(array_values($set));

// Truco eficiente: usar las CLAVES de un array como set
$vistos = [];
foreach (["a", "b", "a"] as $x) {
    $vistos[$x] = true;
}
print_r(array_keys($vistos));                 // [a, b]
var_dump(isset($vistos["a"]));                 // búsqueda O(1)

// Operaciones de conjuntos
$a = [1, 2, 3, 4];
$b = [3, 4, 5];
print_r(array_values(array_intersect($a, $b)));         // [3,4]   intersección
print_r(array_values(array_diff($a, $b)));              // [1,2]   diferencia
print_r(array_values(array_unique(array_merge($a, $b)))); // [1..5] unión

// ---------------------------------------------------------------------
// 5. MATRIZ (array de arrays)
// ---------------------------------------------------------------------
$matriz = [
    [1, 2, 3],
    [4, 5, 6],
];
echo $matriz[1][2] . "\n";        // 6
foreach ($matriz as $fila) {
    echo implode(" ", $fila) . "\n";
}

// ---------------------------------------------------------------------
// 6. LISTA ENLAZADA (para entender la idea, como en Estructuras de Datos)
// ---------------------------------------------------------------------
class Nodo {
    public function __construct(
        public mixed $valor,
        public ?Nodo $siguiente = null
    ) {}
}

class ListaEnlazada {
    private ?Nodo $cabeza = null;
    private int $tamanio = 0;

    public function agregarAlPrincipio(mixed $valor): void {
        $this->cabeza = new Nodo($valor, $this->cabeza);
        $this->tamanio++;
    }

    public function aArray(): array {
        $res = [];
        for ($n = $this->cabeza; $n !== null; $n = $n->siguiente) {
            $res[] = $n->valor;
        }
        return $res;
    }

    public function tamanio(): int { return $this->tamanio; }
}

$lista = new ListaEnlazada();
$lista->agregarAlPrincipio(3);
$lista->agregarAlPrincipio(2);
$lista->agregarAlPrincipio(1);
print_r($lista->aArray());        // [1,2,3]
echo $lista->tamanio() . "\n";
