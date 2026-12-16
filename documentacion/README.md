# Documentación: fundamentos de PHP, JavaScript y Python

Hay un archivo por tema, y cada tema está en los tres lenguajes con los mismos ejemplos, para que puedas compararlos. Todos los archivos se pueden ejecutar: leé el código, corrélo y modificalo.

| # | Tema | Qué incluye |
|---|------|-------------|
| 01 | básicos | variables, tipos, strings, condicionales, iteración, arrays/listas |
| 02 | estructuras | diccionarios, pilas, colas, colas de prioridad, sets, matrices, lista enlazada |
| 03 | funciones | parámetros, closures, recursión, callbacks (en JS, async/await) |
| 04 | objetos | clases, encapsulamiento, herencia, interfaces, polimorfismo, enums |
| 05 | excepciones | try/catch, errores propios, encadenar causas, errores → códigos HTTP |
| 06 | base de datos | conexión, consultas preparadas, JOIN, GROUP BY, transacciones |
| 07 | objetos y BD | Modelo + DAO + Servicio (cómo se arma una app real) |
| 08 | json | serializar y parsear, objetos propios ↔ JSON |
| 09 | http/api | API REST completa: rutas, métodos, códigos de estado, validación |
| 10 | validación y seguridad | inyección SQL, XSS, hash de contraseñas, sesiones, tokens |
| 11 | tests | patrón AAA, casos borde, mocks |

## Cómo ejecutar

| Lenguaje | Versión mínima | Comando |
|----------|---------------|---------|
| PHP | 8.1 | `php documentacion/php/01_basicos.php` |
| JavaScript | Node 22.13 | `node documentacion/js/01_basicos.js` |
| Python | 3.10 | `python documentacion/python/01_basicos.py` |

Algunos temas se ejecutan distinto:

- **09 (APIs):** levantan un servidor. Ejecutá los comandos `curl` que figuran al principio de cada archivo. En PowerShell escribí `curl.exe` en lugar de `curl`.
- **11 en JS:** se corre con `node --test documentacion/js/11_tests.js`.
- **PHP con SQLite:** si sale el error "could not find driver", habilitá `extension=pdo_sqlite` en `php.ini`.

## Orden sugerido

1. Del 01 al 05 en PHP: es la base del lenguaje que vas a usar en la prueba.
2. Del 06 al 07 en PHP: base de datos y la arquitectura de capas.
3. Del 09 al 10 en PHP: web y seguridad.
4. Los mismos temas en JS y Python, comparando con PHP.
