# Simulacro de prueba técnica (sábado)

**Tiempo:** 90 minutos, con cronómetro.

**Reglas:**

- Sin documentación, sin Google, sin IA y sin ejecutar el código hasta terminar. Si la prueba real es en papel, hacé este simulacro en papel.
- Si no sabés algo, escribí cómo lo encararías. Eso también suma puntos.
- Al terminar, pasale todo a Claude para que lo corrija como si fuera el jurado.

Estos ejercicios no están en ningún otro archivo del repo, a propósito: tienen que ser nuevos para vos.

---

## Parte A: programación (40 min), en el lenguaje que elijas

### A1. Resumen de notas
Escribí una función `resumen_notas(alumnos)` que reciba una lista de alumnos con `nombre` y `nota` y devuelva:

```
{
  "aprobados": cantidad con nota >= 4,
  "desaprobados": cantidad con nota < 4,
  "promedio": promedio general redondeado a 2 decimales (0 si la lista está vacía),
  "mejor": nombre del alumno con la nota más alta (None/null si la lista está vacía)
}
```

### A2. Estacionamiento
Escribí una clase `Estacionamiento` con:

- **Constructor `Estacionamiento(capacidad)`:** cantidad máxima de autos.
- **`ingresar(patente)`:** registra el auto. Lanza un error si está lleno o si esa patente ya está adentro.
- **`salir(patente)`:** saca el auto. Lanza un error si esa patente no está.
- **`lugares_libres()`:** devuelve cuántos lugares quedan.
- **`esta_adentro(patente)`:** devuelve verdadero o falso.

Escribí también 3 líneas de código que la usen, como ejemplo.

---

## Parte B: SQL (25 min)

```
usuarios (id, nombre, area)
tickets  (id, titulo, prioridad, estado, usuario_id, fecha)
```

- **B1.** Título, prioridad y nombre del usuario de los tickets con estado `'abierto'`, ordenados por prioridad (de 1 a 3).
- **B2.** Cantidad de tickets por área (columnas: `area`, `cantidad`), solo de las áreas con más de 5 tickets.
- **B3.** Cambiar a `'cerrado'` el estado del ticket con id 7.
- **B4.** Los usuarios que nunca crearon un ticket.

---

## Parte C: leer código (10 min)

¿Qué hace esta función? ¿Tiene algún error? Si lo tiene, ¿cómo lo corregirías?

```python
def contar_aprobados(alumnos):
    contador = 0
    for alumno in alumnos:
        if alumno["nota"] > 4:
            contador = 1
    return contador
```

---

## Parte D: conceptos (15 min)

Respondé cada pregunta en 2 o 3 líneas:

1. ¿Qué diferencia hay entre una clase abstracta y una interfaz?
2. ¿Qué es la inyección SQL y cómo se previene?
3. ¿Qué diferencia hay entre una base relacional y una NoSQL? Dá un ejemplo de uso de cada una.
4. Un usuario te avisa que un formulario de la universidad "se cuelga al guardar". Contá paso a paso qué harías.
