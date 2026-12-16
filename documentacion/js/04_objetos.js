// =====================================================================
// 04 - PROGRAMACIÓN ORIENTADA A OBJETOS EN JAVASCRIPT
// Clases, encapsulamiento (#privado), getters/setters, herencia,
// "interfaces" (duck typing), polimorfismo, static, "enums".
// Ejecutar:  node 04_objetos.js
// =====================================================================

// ---------------------------------------------------------------------
// 1. CLASE + ENCAPSULAMIENTO
// ---------------------------------------------------------------------
class CuentaBancaria {
  #saldo = 0;              // # = privado de verdad (no accesible desde afuera)

  constructor(titular) {
    this.titular = titular;   // público
  }

  depositar(monto) {
    if (monto <= 0) throw new RangeError("El monto debe ser positivo");
    this.#saldo += monto;
  }

  extraer(monto) {
    if (monto > this.#saldo) throw new Error("Saldo insuficiente");
    this.#saldo -= monto;
  }

  get saldo() {            // getter: se usa como propiedad (cuenta.saldo)
    return this.#saldo;
  }
}

const cuenta = new CuentaBancaria("Ana");
cuenta.depositar(1000);
cuenta.extraer(300);
console.log(`${cuenta.titular}: ${cuenta.saldo}`);   // Ana: 700
// cuenta.#saldo = 5;   // SyntaxError

// ---------------------------------------------------------------------
// 2. HERENCIA (extends / super)
// ---------------------------------------------------------------------
class Persona {
  constructor(nombre, edad) {
    this.nombre = nombre;
    this.edad = edad;
  }
  presentarse() {
    return `Soy ${this.nombre} y tengo ${this.edad} años`;
  }
}

class Alumno extends Persona {
  #legajo;
  constructor(nombre, edad, legajo) {
    super(nombre, edad);           // obligatorio antes de usar this
    this.#legajo = legajo;
  }
  presentarse() {                  // override
    return `${super.presentarse()}, legajo ${this.#legajo}`;
  }
}

const alumno = new Alumno("Luis", 22, "A-123");
console.log(alumno.presentarse());
console.log(alumno instanceof Persona);   // true

// ---------------------------------------------------------------------
// 3. "INTERFACES" Y POLIMORFISMO
// ---------------------------------------------------------------------
// JS no tiene interfaces: vale el duck typing ("si tiene el método enviar, sirve").
// (TypeScript sí tiene `interface`.)
class NotificadorEmail {
  enviar(destino, msj) { console.log(`[EMAIL a ${destino}] ${msj}`); }
}
class NotificadorSMS {
  enviar(destino, msj) { console.log(`[SMS a ${destino}] ${msj}`); }
}
function avisarATodos(notificadores, msj) {
  for (const n of notificadores) n.enviar("usuario", msj);   // polimorfismo
}
avisarATodos([new NotificadorEmail(), new NotificadorSMS()], "Tu ticket fue resuelto");

// ---------------------------------------------------------------------
// 4. "CLASE ABSTRACTA" (simulada)
// ---------------------------------------------------------------------
class Figura {
  constructor() {
    if (new.target === Figura) throw new TypeError("Figura es abstracta");
  }
  area() { throw new Error("Implementar area() en la subclase"); }
  describir() { return `${this.constructor.name} con área ${this.area().toFixed(2)}`; }
}
class Circulo extends Figura {
  constructor(radio) { super(); this.radio = radio; }
  area() { return Math.PI * this.radio ** 2; }
}
class Rectangulo extends Figura {
  constructor(base, altura) { super(); this.base = base; this.altura = altura; }
  area() { return this.base * this.altura; }
}
for (const f of [new Circulo(1), new Rectangulo(2, 3)]) console.log(f.describir());

// ---------------------------------------------------------------------
// 5. STATIC
// ---------------------------------------------------------------------
class Contador {
  static MAXIMO = 100;
  static #instancias = 0;
  constructor() { Contador.#instancias++; }
  static cantidad() { return Contador.#instancias; }
}
new Contador(); new Contador();
console.log(Contador.cantidad(), Contador.MAXIMO);

// ---------------------------------------------------------------------
// 6. "ENUM" con Object.freeze
// ---------------------------------------------------------------------
const EstadoTicket = Object.freeze({
  ABIERTO: "abierto",
  EN_CURSO: "en_curso",
  CERRADO: "cerrado",
});
console.log(EstadoTicket.EN_CURSO, Object.values(EstadoTicket));

// ---------------------------------------------------------------------
// 7. toString, objetos literales y referencias
// ---------------------------------------------------------------------
class Producto {
  constructor(nombre, precio) { this.nombre = nombre; this.precio = precio; }
  toString() { return `${this.nombre} ($${this.precio})`; }
}
const prod = new Producto("Teclado", 1000);
console.log(`${prod}`);

const aumentar = (p) => { p.precio *= 1.1; };
aumentar(prod);
console.log(prod.precio);                 // 1100 (se modificó el original)
const copia = { ...prod };                // copia superficial (pierde los métodos de la clase)
const copiaProfunda = structuredClone({ a: { b: 1 } });
console.log(copia, copiaProfunda);

// Objeto literal (sin clase), muy común en JS
const config = {
  version: "1.0",
  mostrar() { return `v${this.version}`; },
};
console.log(config.mostrar());

// ---------------------------------------------------------------------
// 8. EJEMPLO INTEGRADOR: Ticket + MesaDeAyuda
// ---------------------------------------------------------------------
class Ticket {
  #estado = EstadoTicket.ABIERTO;

  constructor(titulo, prioridad = 3) {
    if (![1, 2, 3].includes(prioridad)) throw new RangeError("Prioridad entre 1 y 3");
    this.titulo = titulo;
    this.prioridad = prioridad;
  }

  tomar() {
    if (this.#estado !== EstadoTicket.ABIERTO) throw new Error("Solo se puede tomar un ticket abierto");
    this.#estado = EstadoTicket.EN_CURSO;
  }

  cerrar() {
    if (this.#estado !== EstadoTicket.EN_CURSO) throw new Error("Solo se puede cerrar un ticket en curso");
    this.#estado = EstadoTicket.CERRADO;
  }

  get estado() { return this.#estado; }
}

class MesaDeAyuda {
  #tickets = [];
  agregar(t) { this.#tickets.push(t); }
  abiertos() { return this.#tickets.filter((t) => t.estado === EstadoTicket.ABIERTO); }
  porPrioridad() { return [...this.#tickets].sort((a, b) => a.prioridad - b.prioridad); }
}

const mesa = new MesaDeAyuda();
const t1 = new Ticket("No anda el SIU", 1);
const t2 = new Ticket("Cambiar contraseña", 3);
mesa.agregar(t1);
mesa.agregar(t2);
t1.tomar();
console.log("Abiertos:", mesa.abiertos().length);
for (const t of mesa.porPrioridad()) console.log(`- [${t.prioridad}] ${t.titulo} (${t.estado})`);

try {
  t2.cerrar();
} catch (e) {
  console.log("Error:", e.message);
}
