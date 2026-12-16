# Respuestas modelo: preguntas de conceptos

Estas respuestas son una guía. Lo que vale es que digas lo mismo **con tus palabras** y con un ejemplo.

## Programación
1. **Estructurada contra orientada a objetos.** La programación estructurada organiza el programa en funciones que procesan datos, usando secuencia, selección e iteración. La orientada a objetos junta los datos y el comportamiento en objetos que se mandan mensajes. Por ejemplo, en vez de una función `cerrar_ticket(ticket)`, el ticket sabe cerrarse solo con `ticket.cerrar()`.
2. **Clase y objeto.** La clase es el molde, porque define atributos y métodos. El objeto es una instancia concreta de ese molde. `Ticket` es la clase y "Ticket #5: no anda el wifi" es un objeto.
3. **Los tres pilares.**
   - **Encapsulamiento:** ocultar el estado interno y exponer solo métodos. El saldo de una cuenta se cambia con `depositar()`, nunca directamente.
   - **Herencia:** una clase reutiliza y especializa otra. `Gerente` hereda de `Empleado`.
   - **Polimorfismo:** objetos distintos responden al mismo mensaje cada uno a su manera. `figura.area()` funciona para un círculo y para un rectángulo.
4. **Interfaz o clase abstracta.** Es un contrato que dice qué métodos debe tener una clase, sin decir cómo se implementan. Permite programar contra la interfaz: por ejemplo, un `Notificador` que puede ser de email o de SMS, y el código que lo usa no cambia.
5. **Lista contra diccionario.** En una lista se accede por posición (0, 1, 2...) y el orden importa. En un diccionario se accede por clave (`alumno["nombre"]`) y la búsqueda es rápida.
6. **Excepción.** Es un error que corta el flujo normal y se puede capturar con try/catch. Conviene lanzarla cuando la operación no puede seguir, como extraer más dinero que el saldo o recibir un dato inválido.
7. **Recursión.** Es una función que se llama a sí misma. Necesita un caso base que la detenga. Ejemplo: `factorial(n) = n * factorial(n-1)`, con `factorial(1) = 1`.
8. **`==` contra `===`.** `==` compara el valor y convierte los tipos, así que `0 == "0"` da verdadero. `===` compara valor y tipo, así que `0 === "0"` da falso. Conviene usar siempre `===`.

## Bases de datos
9. **Claves.** La clave primaria identifica de forma única cada fila (`alumnos.id`). La clave foránea es una columna que apunta a la clave primaria de otra tabla (`alumnos.carrera_id` → `carreras.id`) y mantiene la integridad entre tablas.
10. **INNER JOIN contra LEFT JOIN.** INNER JOIN trae solo las filas que tienen coincidencia en las dos tablas. LEFT JOIN trae todas las filas de la tabla izquierda y completa con NULL lo que no coincide. Por ejemplo, con LEFT JOIN aparecen las carreras sin alumnos.
11. **GROUP BY y HAVING.** GROUP BY agrupa filas para usar COUNT, SUM, AVG, etc. WHERE filtra filas antes de agrupar; HAVING filtra grupos después de agrupar. Por ejemplo, `HAVING AVG(nota) >= 7`.
12. **Transacción.** Es un conjunto de operaciones que se ejecutan todas o ninguna, con COMMIT o ROLLBACK. Ejemplo: en una transferencia, si falla el depósito se deshace la extracción. ACID significa:
    - **Atomicidad:** se hace todo o nada.
    - **Consistencia:** la base queda siempre en un estado válido.
    - **Aislamiento:** las transacciones simultáneas no se pisan.
    - **Durabilidad:** lo confirmado no se pierde.
13. **Relacional contra NoSQL.** Una base relacional tiene tablas con esquema fijo, relaciones, JOIN y SQL; sirve cuando los datos están estructurados y se necesita integridad (inscripciones, sueldos). Una NoSQL tiene esquema flexible, como documentos (MongoDB) o pares clave-valor (Redis); sirve para datos variables, gran escala o caché.
14. **Normalización.** Es organizar las tablas para no repetir datos. Si el nombre de la carrera se repite en cada alumno, cambiarlo obliga a actualizar muchas filas y se generan inconsistencias. Por eso se guarda una sola vez en `carreras` y los alumnos la referencian con `carrera_id`.
15. **Índice.** Es una estructura que acelera las búsquedas por una columna, como el índice de un libro. Conviene crearlo en columnas que se usan mucho en WHERE o en JOIN. Como contrapartida, ocupa espacio y hace un poco más lentos los INSERT y UPDATE.

## Web
16. **Qué pasa al escribir una URL.** El DNS traduce el dominio a una IP. El navegador abre una conexión (TLS si es HTTPS) y manda un pedido HTTP GET. El servidor procesa (por ejemplo, PHP consulta la base) y responde con HTML. El navegador lo muestra y pide además el CSS, el JS y las imágenes.
17. **GET contra POST.** GET sirve para pedir datos: los parámetros van en la URL, se puede guardar en favoritos y no debería modificar nada. POST sirve para enviar datos que crean o modifican algo: los datos van en el cuerpo del pedido.
18. **API REST.** Es una interfaz para que otros sistemas usen recursos a través de HTTP, por ejemplo `/tickets`. Los métodos son:
    - **GET:** leer.
    - **POST:** crear.
    - **PUT o PATCH:** modificar.
    - **DELETE:** borrar.

    Las respuestas suelen ir en JSON, y cada pedido es independiente del anterior (no guarda estado).
19. **Códigos de estado HTTP.**
    - **200 OK:** salió bien.
    - **201 Created:** se creó el recurso.
    - **400 Bad Request:** el pedido es incorrecto.
    - **401 / 403:** el usuario no está autenticado, o no tiene permiso.
    - **404 Not Found:** el recurso no existe.
    - **500:** error del servidor.
20. **JSON.** Es un formato de texto para intercambiar datos con objetos `{clave: valor}` y arrays `[...]`. Es lo que usan las APIs.
21. **Frontend contra backend.** El frontend es lo que corre en el navegador: HTML, CSS y JS. El backend corre en el servidor (PHP, Python, Node), tiene la lógica de negocio, accede a la base y valida la seguridad.
22. **Sesión y cookie.** HTTP no recuerda quién sos entre un pedido y otro. Una cookie es un dato que el navegador guarda y manda en cada pedido. La sesión guarda los datos del usuario en el servidor y la cookie solo lleva el identificador de esa sesión. Así el sistema sabe que seguís logueado.

## Seguridad
23. **Inyección SQL.** Ocurre cuando el texto que escribe el usuario se pega dentro del SQL y termina cambiando la consulta. Por ejemplo, `' OR '1'='1` hace que la consulta traiga todo. Se evita con consultas preparadas o parametrizadas, donde el dato viaja separado del SQL.
24. **XSS.** Es inyectar JavaScript en una página a través de datos que ingresa el usuario y que después se muestran sin escapar. Se evita escapando al mostrar: `htmlspecialchars` en PHP, `textContent` en JS, o las plantillas que escapan solas.
25. **Contraseñas.** Nunca se guardan en texto plano ni con MD5 o SHA1. Se guardan con un hash lento y con salt, como bcrypt o argon2 (`password_hash` y `password_verify` en PHP). Al hacer login se verifica el hash, nunca se compara el texto.

## Trabajo en equipo y mantenimiento
26. **Git.** Es un sistema de control de versiones.
    - **commit:** guarda una foto de los cambios.
    - **push:** sube los commits al servidor.
    - **pull:** baja los cambios de los demás.
    - **branch:** crea una rama para trabajar sin romper la principal; después se integra con merge o con un pull request.
27. **Merge conflict.** Pasa cuando dos personas cambian las mismas líneas. Git marca las dos versiones; hay que elegir o combinar a mano, probar que funcione y hacer commit.
28. **"El sistema no anda".** Primero escucho y pregunto: qué estaba haciendo, qué mensaje le apareció y desde cuándo pasa. Pido una captura e intento reproducirlo. Reviso los logs. Si es grave, aviso al equipo. Lo corrijo, lo pruebo y le confirmo al usuario que quedó resuelto. Si corresponde, lo dejo documentado.
29. **Sistema desconocido sin documentación.** Lo levanto en un entorno local y lo uso como lo usaría un usuario. Leo la estructura de carpetas, las rutas o puntos de entrada y la base de datos. Sigo el recorrido de un caso concreto desde la pantalla hasta la base. Pregunto a quien lo conozca. Hago cambios chicos y en una rama, y voy documentando lo que aprendo.
30. **Tests.** Verifican automáticamente que el código hace lo que debe. Detectan errores antes de que lleguen a producción y permiten modificar código con confianza, porque si rompés algo, el test falla.
