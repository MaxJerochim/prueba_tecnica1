<?php
// =====================================================================
// 04 - PROGRAMACIÓN ORIENTADA A OBJETOS EN PHP
// Clases, encapsulamiento, herencia, clases abstractas, interfaces,
// polimorfismo, static, traits, enums.
// Ejecutar:  php 04_objetos.php
// =====================================================================
declare(strict_types=1);

// ---------------------------------------------------------------------
// 1. CLASE BÁSICA + ENCAPSULAMIENTO
// ---------------------------------------------------------------------
// Visibilidad: public (todos), protected (la clase y sus hijas), private (solo la clase)
class CuentaBancaria {
    private float $saldo = 0;

    public function __construct(private string $titular) {}
    // ^ "constructor promotion" (PHP 8): declara y asigna $this->titular

    public function depositar(float $monto): void {
        if ($monto <= 0) {
            throw new InvalidArgumentException("El monto debe ser positivo");
        }
        $this->saldo += $monto;
    }

    public function extraer(float $monto): void {
        if ($monto > $this->saldo) {
            throw new RuntimeException("Saldo insuficiente");
        }
        $this->saldo -= $monto;
    }

    // Getter: acceso controlado al estado interno
    public function getSaldo(): float { return $this->saldo; }
    public function getTitular(): string { return $this->titular; }
}

$cuenta = new CuentaBancaria("Ana");
$cuenta->depositar(1000);     // se usa -> para métodos y atributos
$cuenta->extraer(300);
echo $cuenta->getTitular() . ": " . $cuenta->getSaldo() . "\n";   // Ana: 700
// $cuenta->saldo = 999;  // ERROR: es private

// ---------------------------------------------------------------------
// 2. HERENCIA (extends) + parent::
// ---------------------------------------------------------------------
class Persona {
    public function __construct(
        protected string $nombre,
        protected int $edad
    ) {}

    public function presentarse(): string {
        return "Soy {$this->nombre} y tengo {$this->edad} años";
    }
}

class Alumno extends Persona {
    public function __construct(string $nombre, int $edad, private string $legajo) {
        parent::__construct($nombre, $edad);   // llama al constructor del padre
    }

    // Sobrescritura (override)
    public function presentarse(): string {
        return parent::presentarse() . ", legajo {$this->legajo}";
    }
}

$alumno = new Alumno("Luis", 22, "A-123");
echo $alumno->presentarse() . "\n";
var_dump($alumno instanceof Persona);   // true

// ---------------------------------------------------------------------
// 3. INTERFACES (contrato: qué métodos debe tener)
// ---------------------------------------------------------------------
interface Notificador {
    public function enviar(string $destino, string $mensaje): bool;
}

class NotificadorEmail implements Notificador {
    public function enviar(string $destino, string $mensaje): bool {
        echo "[EMAIL a $destino] $mensaje\n";
        return true;
    }
}

class NotificadorSMS implements Notificador {
    public function enviar(string $destino, string $mensaje): bool {
        echo "[SMS a $destino] $mensaje\n";
        return true;
    }
}

// ---------------------------------------------------------------------
// 4. POLIMORFISMO: mismo mensaje, distinto comportamiento
// ---------------------------------------------------------------------
// La función depende de la INTERFAZ, no de una clase concreta
// (esto es inyección de dependencias).
function avisarATodos(array $notificadores, string $mensaje): void {
    foreach ($notificadores as $n) {
        $n->enviar("usuario", $mensaje);
    }
}
avisarATodos([new NotificadorEmail(), new NotificadorSMS()], "Tu ticket fue resuelto");

// ---------------------------------------------------------------------
// 5. CLASES ABSTRACTAS (no se instancian; definen métodos a completar)
// ---------------------------------------------------------------------
abstract class Figura {
    abstract public function area(): float;

    // Método concreto que usa uno abstracto (patrón "template method")
    public function describir(): string {
        return static::class . " con área " . round($this->area(), 2);
    }
}

class Circulo extends Figura {
    public function __construct(private float $radio) {}
    public function area(): float { return M_PI * $this->radio ** 2; }
}

class Rectangulo extends Figura {
    public function __construct(private float $base, private float $altura) {}
    public function area(): float { return $this->base * $this->altura; }
}

$figuras = [new Circulo(1), new Rectangulo(2, 3)];
foreach ($figuras as $f) {
    echo $f->describir() . "\n";
}
// new Figura();  // ERROR: es abstracta

// ---------------------------------------------------------------------
// 6. STATIC y CONSTANTES DE CLASE (se usan con ::)
// ---------------------------------------------------------------------
class Contador {
    public const MAXIMO = 100;
    private static int $instancias = 0;

    public function __construct() { self::$instancias++; }

    public static function cantidad(): int { return self::$instancias; }
}
new Contador(); new Contador();
echo Contador::cantidad() . "\n";   // 2
echo Contador::MAXIMO . "\n";       // 100

// ---------------------------------------------------------------------
// 7. ENUMS (PHP 8.1) - ideal para estados
// ---------------------------------------------------------------------
enum EstadoTicket: string {
    case ABIERTO  = 'abierto';
    case EN_CURSO = 'en_curso';
    case CERRADO  = 'cerrado';

    public function etiqueta(): string {
        return match ($this) {
            self::ABIERTO  => "Abierto",
            self::EN_CURSO => "En curso",
            self::CERRADO  => "Cerrado",
        };
    }
}
$estado = EstadoTicket::from('en_curso');   // desde string (ej: viene de la BD)
echo $estado->etiqueta() . " / " . $estado->value . "\n";

// ---------------------------------------------------------------------
// 8. TRAITS (reutilizar código sin herencia)
// ---------------------------------------------------------------------
trait ConFechaCreacion {
    private string $creadoEn;
    public function marcarCreacion(): void { $this->creadoEn = date('Y-m-d H:i:s'); }
    public function getCreadoEn(): string { return $this->creadoEn; }
}

class Comentario {
    use ConFechaCreacion;
    public function __construct(public string $texto) { $this->marcarCreacion(); }
}
$c = new Comentario("Hola");
echo "Comentario creado: " . $c->getCreadoEn() . "\n";

// ---------------------------------------------------------------------
// 9. MÉTODOS MÁGICOS útiles
// ---------------------------------------------------------------------
class Producto {
    public function __construct(public string $nombre, public float $precio) {}

    // Se llama al convertir el objeto a string (echo $producto)
    public function __toString(): string {
        return "{$this->nombre} (\${$this->precio})";
    }
}
echo new Producto("Mouse", 15000) . "\n";

// ---------------------------------------------------------------------
// 10. OBJETOS SE PASAN COMO REFERENCIA (manejador)
// ---------------------------------------------------------------------
function aumentar(Producto $p): void { $p->precio *= 1.1; }
$prod = new Producto("Teclado", 1000);
aumentar($prod);
echo $prod->precio . "\n";     // 1100 -> el objeto original cambió

$copia = clone $prod;          // copia independiente
$copia->precio = 1;
echo $prod->precio . "\n";     // 1100 (no cambió)

// ---------------------------------------------------------------------
// 11. EJEMPLO INTEGRADOR: Ticket con reglas de negocio
// ---------------------------------------------------------------------
class Ticket {
    private EstadoTicket $estado = EstadoTicket::ABIERTO;

    public function __construct(
        private string $titulo,
        private int $prioridad = 3
    ) {
        if ($prioridad < 1 || $prioridad > 3) {
            throw new InvalidArgumentException("Prioridad entre 1 y 3");
        }
    }

    public function tomar(): void {
        if ($this->estado !== EstadoTicket::ABIERTO) {
            throw new LogicException("Solo se puede tomar un ticket abierto");
        }
        $this->estado = EstadoTicket::EN_CURSO;
    }

    public function cerrar(): void {
        if ($this->estado !== EstadoTicket::EN_CURSO) {
            throw new LogicException("Solo se puede cerrar un ticket en curso");
        }
        $this->estado = EstadoTicket::CERRADO;
    }

    public function getEstado(): EstadoTicket { return $this->estado; }
    public function getTitulo(): string { return $this->titulo; }
    public function getPrioridad(): int { return $this->prioridad; }
}

class MesaDeAyuda {
    /** @var Ticket[] */
    private array $tickets = [];

    public function agregar(Ticket $t): void { $this->tickets[] = $t; }

    public function abiertos(): array {
        return array_values(array_filter(
            $this->tickets,
            fn(Ticket $t) => $t->getEstado() === EstadoTicket::ABIERTO
        ));
    }

    public function porPrioridad(): array {
        $copia = $this->tickets;
        usort($copia, fn($a, $b) => $a->getPrioridad() <=> $b->getPrioridad());
        return $copia;
    }
}

$mesa = new MesaDeAyuda();
$t1 = new Ticket("No anda el SIU", 1);
$t2 = new Ticket("Cambiar contraseña", 3);
$mesa->agregar($t1);
$mesa->agregar($t2);
$t1->tomar();
echo "Abiertos: " . count($mesa->abiertos()) . "\n";   // 1
foreach ($mesa->porPrioridad() as $t) {
    echo "- [{$t->getPrioridad()}] {$t->getTitulo()} ({$t->getEstado()->etiqueta()})\n";
}

try {
    $t2->cerrar();   // está abierto, no en curso
} catch (LogicException $e) {
    echo "Error: " . $e->getMessage() . "\n";
}
