<?php
// =====================================================================
// 07 - OBJETOS + BASE DE DATOS (Modelo, DAO/Repositorio, Servicio)
// Así se organiza una app real: cada capa tiene UNA responsabilidad.
//
//   Controlador/API  ->  Servicio (reglas de negocio)  ->  DAO (SQL)  ->  BD
//                              usa objetos del Modelo
//
// Ejecutar:  php 07_objetos_y_bd.php
// =====================================================================
declare(strict_types=1);

// ---------------------------------------------------------------------
// 1. CONEXIÓN centralizada (un solo lugar crea el PDO)
// ---------------------------------------------------------------------
class Database {
    private static ?PDO $instancia = null;

    // Singleton simple: siempre devuelve la misma conexión
    public static function conexion(string $dsn = "sqlite::memory:"): PDO {
        if (self::$instancia === null) {
            self::$instancia = new PDO($dsn);
            self::$instancia->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
            self::$instancia->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);
        }
        return self::$instancia;
    }
}

// ---------------------------------------------------------------------
// 2. MODELO: el objeto de dominio, con sus reglas. No sabe nada de SQL.
// ---------------------------------------------------------------------
class Ticket {
    public const ESTADOS = ['abierto', 'en_curso', 'cerrado'];

    public function __construct(
        private string $titulo,
        private string $descripcion = "",
        private int $prioridad = 3,
        private string $estado = 'abierto',
        private ?int $id = null,
        private ?string $creadoEn = null,
    ) {
        if (trim($titulo) === "") throw new InvalidArgumentException("El título es obligatorio");
        if ($prioridad < 1 || $prioridad > 3) throw new InvalidArgumentException("Prioridad entre 1 y 3");
        if (!in_array($estado, self::ESTADOS, true)) throw new InvalidArgumentException("Estado inválido");
    }

    // Reglas de negocio
    public function tomar(): void {
        if ($this->estado !== 'abierto') throw new LogicException("Solo se toma un ticket abierto");
        $this->estado = 'en_curso';
    }

    public function cerrar(): void {
        if ($this->estado !== 'en_curso') throw new LogicException("Solo se cierra un ticket en curso");
        $this->estado = 'cerrado';
    }

    // Mapeo fila de BD -> objeto
    public static function desdeFila(array $f): Ticket {
        return new Ticket($f['titulo'], $f['descripcion'], (int)$f['prioridad'],
                          $f['estado'], (int)$f['id'], $f['creado_en']);
    }

    // Objeto -> array (para JSON)
    public function aArray(): array {
        return [
            'id' => $this->id, 'titulo' => $this->titulo, 'descripcion' => $this->descripcion,
            'prioridad' => $this->prioridad, 'estado' => $this->estado, 'creado_en' => $this->creadoEn,
        ];
    }

    public function getId(): ?int { return $this->id; }
    public function setId(int $id): void { $this->id = $id; }
    public function getTitulo(): string { return $this->titulo; }
    public function getDescripcion(): string { return $this->descripcion; }
    public function getPrioridad(): int { return $this->prioridad; }
    public function getEstado(): string { return $this->estado; }
}

// ---------------------------------------------------------------------
// 3. DAO (Data Access Object): TODO el SQL vive acá
// ---------------------------------------------------------------------
interface TicketRepositorio {
    public function guardar(Ticket $t): Ticket;
    public function buscarPorId(int $id): ?Ticket;
    /** @return Ticket[] */
    public function listar(?string $estado = null): array;
    public function eliminar(int $id): bool;
}

class TicketDAO implements TicketRepositorio {
    public function __construct(private PDO $db) {}   // inyección de dependencia

    public function crearTabla(): void {
        $this->db->exec("
            CREATE TABLE IF NOT EXISTS tickets (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo      TEXT NOT NULL,
                descripcion TEXT DEFAULT '',
                prioridad   INTEGER NOT NULL DEFAULT 3,
                estado      TEXT NOT NULL DEFAULT 'abierto',
                creado_en   TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ");
    }

    // INSERT si no tiene id, UPDATE si ya tiene
    public function guardar(Ticket $t): Ticket {
        if ($t->getId() === null) {
            $stmt = $this->db->prepare(
                "INSERT INTO tickets (titulo, descripcion, prioridad, estado) VALUES (?, ?, ?, ?)"
            );
            $stmt->execute([$t->getTitulo(), $t->getDescripcion(), $t->getPrioridad(), $t->getEstado()]);
            $t->setId((int)$this->db->lastInsertId());
        } else {
            $stmt = $this->db->prepare(
                "UPDATE tickets SET titulo = ?, descripcion = ?, prioridad = ?, estado = ? WHERE id = ?"
            );
            $stmt->execute([$t->getTitulo(), $t->getDescripcion(), $t->getPrioridad(), $t->getEstado(), $t->getId()]);
        }
        return $t;
    }

    public function buscarPorId(int $id): ?Ticket {
        $stmt = $this->db->prepare("SELECT * FROM tickets WHERE id = ?");
        $stmt->execute([$id]);
        $fila = $stmt->fetch();
        return $fila ? Ticket::desdeFila($fila) : null;
    }

    public function listar(?string $estado = null): array {
        if ($estado === null) {
            $stmt = $this->db->query("SELECT * FROM tickets ORDER BY prioridad, id");
        } else {
            $stmt = $this->db->prepare("SELECT * FROM tickets WHERE estado = ? ORDER BY prioridad, id");
            $stmt->execute([$estado]);
        }
        return array_map([Ticket::class, 'desdeFila'], $stmt->fetchAll());
    }

    public function eliminar(int $id): bool {
        $stmt = $this->db->prepare("DELETE FROM tickets WHERE id = ?");
        $stmt->execute([$id]);
        return $stmt->rowCount() > 0;
    }
}

// ---------------------------------------------------------------------
// 4. SERVICIO: casos de uso. Coordina modelo + DAO.
// ---------------------------------------------------------------------
class TicketNoEncontrado extends RuntimeException {}

class MesaDeAyudaService {
    public function __construct(private TicketRepositorio $repo) {}

    public function abrirTicket(string $titulo, string $descripcion, int $prioridad): Ticket {
        return $this->repo->guardar(new Ticket($titulo, $descripcion, $prioridad));
    }

    public function tomarTicket(int $id): Ticket {
        $t = $this->obtener($id);
        $t->tomar();                     // la regla vive en el modelo
        return $this->repo->guardar($t); // la persistencia en el DAO
    }

    public function cerrarTicket(int $id): Ticket {
        $t = $this->obtener($id);
        $t->cerrar();
        return $this->repo->guardar($t);
    }

    public function pendientes(): array {
        return array_merge($this->repo->listar('abierto'), $this->repo->listar('en_curso'));
    }

    private function obtener(int $id): Ticket {
        return $this->repo->buscarPorId($id) ?? throw new TicketNoEncontrado("Ticket #$id no existe");
    }
}

// ---------------------------------------------------------------------
// 5. USO (esto lo haría el controlador / la API)
// ---------------------------------------------------------------------
$dao = new TicketDAO(Database::conexion());
$dao->crearTabla();
$servicio = new MesaDeAyudaService($dao);

$t1 = $servicio->abrirTicket("No anda el SIU", "Da error 500 al loguear", 1);
$t2 = $servicio->abrirTicket("Pedido de cuenta", "Alta de usuario nuevo", 2);
$servicio->abrirTicket("Cambiar mouse", "", 3);

$servicio->tomarTicket($t1->getId());
$servicio->cerrarTicket($t1->getId());
$servicio->tomarTicket($t2->getId());

echo "Pendientes:\n";
foreach ($servicio->pendientes() as $t) {
    echo "  #{$t->getId()} [{$t->getEstado()}] {$t->getTitulo()}\n";
}

try {
    $servicio->cerrarTicket(999);
} catch (TicketNoEncontrado $e) {
    echo "Error: {$e->getMessage()}\n";
}

try {
    $servicio->cerrarTicket($t1->getId());   // ya está cerrado
} catch (LogicException $e) {
    echo "Error: {$e->getMessage()}\n";
}

echo json_encode($dao->buscarPorId(2)->aArray(), JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE) . "\n";

// ¿Por qué separar así?
// - Cambiar SQLite por MySQL: solo toca Database/DAO.
// - Las reglas (tomar/cerrar) se testean sin base de datos.
// - El servicio depende de una INTERFAZ: en tests se usa un repositorio falso en memoria.
// Es el mismo patrón que se ve en Estrategias de Persistencia (DAO/Repository).
