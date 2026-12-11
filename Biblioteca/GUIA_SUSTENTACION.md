# Guía de sustentación — Biblioteca (para Erick y su bina)

> Si los nervios te traicionan: respira, abre esta guía, lee el paso donde
> vas y di en voz alta qué opción del menú vas a pulsar y qué estructura se
> mueve. El programa ya está probado; solo tienes que recorrerlo.

## 1. Antes de empezar (5 minutos)

- [ ] Abre la carpeta `Biblioteca` en la terminal.
- [ ] Corre el programa una vez para calentarlo: `python main.py` (o
      `python3 main.py`) y sal con `0`. Tiene que aparecer "Datos de prueba
      cargados".
- [ ] Ten abiertos `main.py` y `estructuras.py` por si el docente pide ver
      el código.
- [ ] Ten esta guía impresa o abierta al lado. No es trampa: es tu guion.

## 2. Cómo correr el programa

```bash
cd Biblioteca
python main.py
```

## 3. Guion de la demo (qué pulsar y qué decir)

| Paso | Pulsa | Qué pasa (y qué dices) |
|---|---|---|
| 1 | — | "Es una biblioteca universitaria. Al arrancar ya trae 10 libros, 3 bibliotecarios y 4 solicitudes; el programa atiende 2 y devuelve 1, así que todo está demostrable." |
| 2 | `5` | Ver estantes (matriz 3 × 5). "Los `----` son celdas vacías: los libros 101 y 103 ya salieron prestados." |
| 3 | `6` | Préstamos activos (Lista Doble). "Queda 1 activo: Sofía, Redes, lo atendió Luis." |
| 4 | `7` | Reporte historial por ID (Inserción). "El historial ordenado por ID de libro con ordenamiento por inserción." |
| 5 | `8` | Reporte préstamos por prioridad (Quicksort). "Ordenado por prioridad: 1 docente, 2 posgrado, 3 general." |
| 6 | `1` | Nueva solicitud. Ejemplo: usuario `Ana`, libro `104`, prioridad `2`. "Entra al final de la cola." |
| 7 | `2` | Atender siguiente. "Sale Pedro, Física, y lo atiende Marta: el turno circular avanzó Ana → Luis → Marta." |
| 8 | `3` | Devolver. Ejemplo: préstamo `2`. "Sale de la Lista Doble, el libro va a la pila y el préstamo pasa al historial." |
| 9 | `4` | Reacomodar. "Sale el último libro de la pila y vuelve al primer estante libre." |
| 10 | `5` y `6` | Vuelve a ver estantes y préstamos para cerrar: "El libro volvió a su lugar y el ciclo quedó completo." |

## 4. Mapa rápido: opción del menú → estructura → archivo

| Opción | Estructura que se mueve | Dónde está en el código |
|---|---|---|
| 1. Solicitar | Cola (enqueue) | `main.py` → `Biblioteca.solicitar()` · `estructuras.py` → `Cola.enqueue()` |
| 2. Atender | Cola → Matriz → Lista Doble (+ Lista Circular) | `main.py` → `Biblioteca.atender()` |
| 3. Devolver | Lista Doble → Pila → Lista Simple | `main.py` → `Biblioteca.devolver()` |
| 4. Reacomodar | Pila → Matriz | `main.py` → `Biblioteca.reacomodar()` |
| 5. Estantes | Matriz | `main.py` → `mostrar_estantes()` |
| 6. Préstamos activos | Lista Doble (recorrido) | `estructuras.py` → `ListaDoble.recorrer()` |
| 7. Historial por ID | Lista Simple + Inserción | `ordenamiento.py` → `insercion_sort()` |
| 8. Préstamos por prioridad | Lista Simple + Quicksort | `ordenamiento.py` → `quicksort()` |

## 5. Reparto sugerido (ajústenlo como quieran)

- **Erick:** presenta el proyecto, la matriz, la cola y la lista doble, y
  hace la demo de los pasos 2, 3, 6, 7 y 8.
- **Bina:** explica la lista circular, la pila, la lista simple y los dos
  ordenamientos, y hace la demo de los pasos 4, 5, 9 y 10.
- Los dos deben saber explicar el flujo completo: si uno se traba, el otro
  sigue con el paso siguiente de la tabla. La rúbrica es individual (30
  puntos), así que cada quien debe dominar su parte **y** el flujo general.

## 6. Preguntas probables del docente (con respuesta corta)

**1. "Traza qué pasa al eliminar el préstamo del medio de la Lista Doble."**
En `ListaDoble.eliminar_nodo()` se reconectan los vecinos: el `anterior`
apunta al `siguiente` del nodo eliminado y el `siguiente` apunta al
`anterior`. Si es el primero, la cabeza pasa al siguiente; si es el último,
la cola pasa al anterior. El nodo eliminado se devuelve y nadie pierde la
referencia al resto de la lista.

**2. "¿Cómo avanza el turno en la Lista Circular?"**
`ListaCircular` tiene un puntero `turno`. `actual()` devuelve a quién le
toca y `avanzar()` mueve `turno` a `turno.siguiente`. Como el último apunta
al primero, el turno vuelve a Ana después de Marta sin reiniciar nada.

**3. "¿Qué pasa si la cola está llena?"**
`Cola.enqueue()` revisa `is_full()` (máximo 5) y lanza `EstructuraLlena`
("Overflow: la cola está llena"). El `try/except` de `main()` lo atrapa y
muestra "Error: ..." sin romper el programa.

**4. "¿Qué pasa si la pila está vacía y pides reacomodar?"**
`Pila.pop()` revisa `is_empty()` y lanza `EstructuraVacia` ("Underflow: la
pila está vacía"). Igual: se muestra el error y el menú sigue.

**5. "Pedí un libro que no está en los estantes. ¿Qué pasa?"**
En `atender()`, si `buscar()` no encuentra el libro, se lanza
`LibroNoDisponible` y la solicitud **se queda en la cola** (no se hace
`dequeue()`), así que se puede atender después.

**6. "¿Por qué no usaron `.append()` ni `.sort()`?"**
Porque la evaluación lo prohíbe: todo se resuelve con nodos y punteros.
La única `list` de Python es la matriz de tamaño fijo. Los ordenamientos
son propios: inserción con `insertar_ordenado` y quicksort con partición
en menores/iguales/mayores.

**7. "Explica el pivote del quicksort."**
El pivote es el primer nodo de la lista (`next(nodos).dato`). El resto se
reparte en tres listas según la clave; después se ordenan recursivamente
`menores` y `mayores` y se concatena `menores + pivote + iguales +
mayores`. El pivote no entra en las particiones porque ya se consumió del
generador.

**8. "¿Cómo ordena la inserción?"**
`insercion_sort` toma cada préstamo del historial y lo inserta en su lugar
con `insertar_ordenado`, que camina la lista hasta encontrar el primer
nodo con clave mayor. Criterio: ID del libro. Es estable.

**9. "¿Dónde se valida la matriz?"**
En `Matriz._validar()`: si la fila o columna está fuera de 3 × 5, lanza
`PosicionInvalida`. `colocar()` además rechaza celdas ocupadas y
`liberar()` rechaza celdas vacías.

**10. "¿Qué criterio usa el reporte por prioridad?"**
`criterio_prioridad` devuelve `(prioridad, id_prestamo)`: primero manda la
prioridad (1 docente, 2 posgrado, 3 general) y a igual prioridad gana el
préstamo más antiguo.

## 7. Si algo sale mal (tabla de errores)

| Mensaje en pantalla | Qué significa | Qué hacer |
|---|---|---|
| `Error: Overflow: la cola está llena` | Ya hay 5 solicitudes en espera | Atiende una solicitud (opción 2) y vuelve a intentar |
| `Error: Overflow: la pila está llena` | Ya hay 5 libros por reacomodar | Reacomoda uno (opción 4) antes de devolver otro |
| `Error: Underflow: la pila está vacía` | No hay libros por reacomodar | No pulses 4 sin haber devuelto antes (opción 3) |
| `Error: Underflow: la cola está vacía` | No hay solicitudes que atender | Registra una solicitud (opción 1) |
| `Error: El libro X no está en los estantes` | Ese libro ya está prestado | La solicitud se quedó en cola; atiende otra o registra otra |
| `Error: No existe el préstamo #X` | Ese ID no está en préstamos activos | Verifícalo con la opción 6 |
| `Error: No hay espacio en los estantes` | La matriz 3 × 5 está llena | No puede pasar con los datos de prueba (hay 15 celdas y 10 libros) |
| `ValueError` (al escribir letras donde va número) | Escribiste texto en ID o prioridad | Vuelve a escribir el número |

## 8. Checklist final antes de sustentar

- [ ] El programa corre y muestra "Datos de prueba cargados".
- [ ] Sé decir de memoria el flujo: Cola → Matriz → Lista Doble → Pila →
      Lista Simple → reporte.
- [ ] Sé dónde está cada algoritmo: inserción y quicksort en
      `ordenamiento.py`; la circular en `estructuras.py`.
- [ ] Sé explicar `eliminar_nodo` y `avanzar` sin leer el código.
- [ ] Mi bina y yo practicamos la demo completa una vez, en orden.
- [ ] Llevamos esta guía abierta (o impresa) por si los nervios nos
      traicionan.
