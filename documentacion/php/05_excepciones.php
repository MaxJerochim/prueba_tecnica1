<?php
// =====================================================================
// 05 - EXCEPCIONES Y MANEJO DE ERRORES EN PHP
// Ejecutar:  php 05_excepciones.php
// =====================================================================
declare(strict_types=1);

// ---------------------------------------------------------------------
// 1. try / catch / finally
// ---------------------------------------------------------------------
function dividir(int $a, int $b): float {
    if ($b === 0) {
        throw new DivisionByZeroError("No se puede dividir por cero");
    }
    return $a / $b;
}

try {
    echo dividir(10, 2) . "\n";
    echo dividir(1, 0) . "\n";          // lanza
    echo "Esto no se ejecuta\n";
} catch (DivisionByZeroError $e) {
    echo "Error: " . $e->getMessage() . "\n";
} finally {
    echo "finally se ejecuta SIEMPRE (haya error o no)\n";
}

// ---------------------------------------------------------------------
// 2. Jerarquía de excepciones de PHP (las más usadas)
// ---------------------------------------------------------------------
// Throwable
//  ├── Error               (errores del motor: TypeError, DivisionByZeroError...)
//  └── Exception
//       ├── InvalidArgumentException   -> parámetro inválido
//       ├── RuntimeException           -> algo falló en ejecución
//       ├── LogicException             -> error de lógica del programa
//       ├── PDOException               -> errores de base de datos
//       └── JsonException              -> error al leer/escribir JSON

// Varios catch: se evalúan en orden, el primero que coincida gana
function procesar(mixed $valor): void {
    try {
        if (!is_numeric($valor)) {
            throw new InvalidArgumentException("'$valor' no es un número");
        }
        if ($valor < 0) {
            throw new RangeException("No se aceptan negativos");
        }
        echo "Procesado: $valor\n";
    } catch (InvalidArgumentException $e) {
        echo "Dato inválido: {$e->getMessage()}\n";
    } catch (RangeException | LengthException $e) {   // capturar varias
        echo "Fuera de rango: {$e->getMessage()}\n";
    }
}
procesar(5);
procesar("abc");
procesar(-3);

// ---------------------------------------------------------------------
// 3. Excepciones propias (de dominio)
// ---------------------------------------------------------------------
class TicketNoEncontradoException extends Exception {
    public function __construct(int $id) {
        parent::__construct("No existe el ticket #$id", 404);
    }
}

class TransicionInvalidaException extends LogicException {}

function buscarTicket(int $id): array {
    $tickets = [1 => "No anda el wifi"];
    if (!isset($tickets[$id])) {
        throw new TicketNoEncontradoException($id);
    }
    return ["id" => $id, "titulo" => $tickets[$id]];
}

try {
    buscarTicket(99);
} catch (TicketNoEncontradoException $e) {
    echo "{$e->getMessage()} (código {$e->getCode()})\n";
}

// ---------------------------------------------------------------------
// 4. Información útil de una excepción
// ---------------------------------------------------------------------
try {
    throw new RuntimeException("Algo falló", 500);
} catch (RuntimeException $e) {
    echo $e->getMessage() . "\n";   // mensaje
    echo $e->getCode() . "\n";      // código
    echo basename($e->getFile()) . ":" . $e->getLine() . "\n";  // dónde
    // echo $e->getTraceAsString();  // pila de llamadas (para logs)
}

// ---------------------------------------------------------------------
// 5. Re-lanzar envolviendo (encadenar con $previous)
// ---------------------------------------------------------------------
class ServicioException extends Exception {}

function guardarEnBase(): void {
    throw new PDOException("SQLSTATE[23000]: clave duplicada");
}

function registrarUsuario(): void {
    try {
        guardarEnBase();
    } catch (PDOException $e) {
        // No exponer detalles técnicos al usuario, pero conservar la causa
        throw new ServicioException("No se pudo registrar el usuario", 0, $e);
    }
}

try {
    registrarUsuario();
} catch (ServicioException $e) {
    echo "Usuario ve: {$e->getMessage()}\n";
    echo "Log interno: {$e->getPrevious()->getMessage()}\n";
}

// ---------------------------------------------------------------------
// 6. TypeError con strict_types
// ---------------------------------------------------------------------
function cuadrado(int $n): int { return $n * $n; }
try {
    cuadrado("5");   // con strict_types=1 un string no se acepta como int
} catch (TypeError $e) {
    echo "TypeError: tipo incorrecto\n";
}

// ---------------------------------------------------------------------
// 7. Buenas prácticas
// ---------------------------------------------------------------------
// - Validar temprano y lanzar excepciones claras (fail fast).
// - Capturar SOLO lo que sabés manejar; lo demás que suba.
// - No dejar catch vacíos (tragarse errores esconde bugs).
// - Al usuario: mensaje amigable. Al log: detalle técnico.
// - En una API: convertir excepciones en códigos HTTP (400, 404, 500).
function aRespuestaHttp(Throwable $e): array {
    return match (true) {
        $e instanceof InvalidArgumentException    => [400, "Datos inválidos"],
        $e instanceof TicketNoEncontradoException => [404, "No encontrado"],
        default                                   => [500, "Error interno"],
    };
}
print_r(aRespuestaHttp(new TicketNoEncontradoException(3)));

// Handler global: atrapa lo que nadie capturó
set_exception_handler(function (Throwable $e) {
    echo "Error no capturado: " . $e->getMessage() . "\n";
});
