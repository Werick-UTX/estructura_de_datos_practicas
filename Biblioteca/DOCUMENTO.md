# Biblioteca Universitaria — Documento del proyecto

**Asignatura:** Estructura de Datos — Evaluación Final 3
**Equipo (bina):** Erick Cruz González y ______________________
**Grupo:** 4-C
**Repositorio:** `Werick-UTX/estructura_de_datos_practicas` — carpeta `Biblioteca`
**Fecha:** diciembre de 2026

## 1. Descripción del proyecto

Se desarrolló una aplicación interactiva en consola, en Python, que simula los
procesos operativos reales de una **biblioteca universitaria**: los estudiantes
solicitan libros en préstamo, el personal atiende las solicitudes por turno, los
libros se retiran de los estantes, se registran los préstamos activos, se
devuelven los libros, se reacomodan en los estantes y se generan reportes
ordenados del historial y de los préstamos.

La biblioteca se eligió porque cada estructura pedida tiene un uso natural en
ella: los estantes son una matriz física, las solicitudes forman una fila, los
préstamos activos se auditan en ambos sentidos, el personal rota por turnos,
los libros devueltos se apilan antes de reacomodarse y los préstamos concluidos
quedan como bitácora histórica. Nada está forzado: cada estructura resuelve
una parte real del flujo de trabajo.

## 2. Dónde va cada estructura

| Componente | Función en la biblioteca | Archivo y clase | Operaciones |
|---|---|---|---|
| Matriz 2D (3 × 5) | Estantes: niveles × repisas donde viven los libros | `estructuras.py` · `Matriz` | `colocar`, `liberar`, `obtener`, `primera_libre`, `buscar` |
| Cola FIFO (máx. 5) | Solicitudes de préstamo en espera, en orden de llegada | `estructuras.py` · `Cola` | `enqueue`, `dequeue`, `peek`, `is_empty` |
| Lista Doble | Préstamos activos (se auditan y se eliminan al devolver) | `estructuras.py` · `ListaDoble` | `insertar_final`, `buscar_nodo`, `eliminar_nodo`, `recorrer` |
| Lista Simple | Historial de préstamos concluidos (bitácora) | `estructuras.py` · `ListaSimple` | `insertar_final`, `insertar_ordenado`, recorrido lineal |
| Lista Circular | Turno rotativo del personal que atiende | `estructuras.py` · `ListaCircular` | `insertar`, `actual`, `avanzar` |
| Pila LIFO (máx. 5) | Libros devueltos pendientes de reacomodo | `estructuras.py` · `Pila` | `push`, `pop`, `peek`, `is_empty` |
| Nodos propios | Unidad de memoria dinámica de todas las listas | `nodos.py` · `NodoSimple`, `NodoDoble` | `dato`, `siguiente`, `anterior` |
| Ordenamiento | Reportes ordenados | `ordenamiento.py` | Inserción y Quicksort (ver §5) |

## 3. Flujo conectado (maqueta del recorrido de un libro)

```
Solicitud (usuario, libro, prioridad)
        │ enqueue
        ▼
   COLA de solicitudes (FIFO, máx. 5)
        │ atender(): peek + buscar en la matriz
        ▼
   MATRIZ 3 × 5 (estantes) ── el libro sale de su celda
        │ se crea el Préstamo; la LISTA CIRCULAR dice quién atiende
        ▼
   LISTA DOBLE (préstamos activos)
        │ devolver(): eliminar_nodo + push a la pila + historial
        ├──────────────────┐
        ▼                  ▼
   PILA (reacomodo)   LISTA SIMPLE (historial)
        │ reacomodar(): pop → primera_libre → matriz
        ▼
   MATRIZ (el libro vuelve a su estante)

   REPORTES: Inserción (historial por ID) · Quicksort (préstamos por prioridad)
```

Un mismo libro recorre todas las estructuras en un solo ciclo operativo: nace
como solicitud en la Cola, ocupa una celda de la Matriz, se administra como
préstamo en la Lista Doble, pasa a la Pila al devolverse, queda registrado en
la Lista Simple y se ordena para el reporte final. La Lista Circular no mueve
libros: mueve el turno del personal que atiende cada préstamo.

## 4. Arquitectura modular

| Archivo | Contenido |
|---|---|
| `nodos.py` | `NodoSimple` (dato, siguiente) y `NodoDoble` (dato, siguiente, anterior). |
| `modelos.py` | Clases propias de la institución: `Libro` (id, título), `Solicitud` (usuario, id_libro, prioridad 1 = docente, 2 = posgrado, 3 = general) y `Prestamo` (id, usuario, libro, prioridad, atendido_por). |
| `estructuras.py` | `Matriz`, `ListaSimple`, `ListaDoble`, `ListaCircular`, `Pila`, `Cola` y las excepciones `EstructuraVacia` (underflow), `EstructuraLlena` (overflow) y `PosicionInvalida`. |
| `ordenamiento.py` | Inserción y Quicksort con sus criterios de comparación (`criterio_id_libro`, `criterio_prioridad`). |
| `main.py` | Clase `Biblioteca` (el flujo conectado), menú de consola, visualización de la matriz y de los reportes, y manejo de excepciones con `try/except`. |

Solo la Matriz usa `list` de Python (arreglo 2D de tamaño fijo inicializado con
`None`), que es el único espacio donde la especificación lo permite.

## 5. Algoritmos de ordenamiento

Se implementaron **dos algoritmos distintos**, sin usar `.sort()` ni `sorted()`,
y se puede ordenar por **dos criterios**.

### 5.1 Inserción — reporte del historial por ID (opción 7)

`insercion_sort` recorre el historial y coloca cada préstamo en su lugar con
`ListaSimple.insertar_ordenado`, que inserta en orden ascendente según la
clave. Criterio: `criterio_id_libro` (ID del libro). Complejidad: O(n²) en el
peor caso; es estable (no cambia el orden relativo de préstamos con el mismo
ID). Se usa en `Biblioteca.reporte_historial()`.

### 5.2 Quicksort — reporte de préstamos por prioridad (opción 8)

`quicksort` toma como pivote el primer nodo de la lista y reparte el resto en
tres listas: `menores`, `iguales` y `mayores` según la clave; luego ordena
recursivamente `menores` y `mayores` y concatena `menores + pivote + iguales +
mayores`. Criterio: `criterio_prioridad`, que ordena primero por prioridad
(1 = docente, 2 = posgrado, 3 = general) y, a igual prioridad, por el préstamo
más antiguo (`id_prestamo`). Complejidad: O(n log n) en promedio, O(n²) en el
peor caso. Se usa en `Biblioteca.reporte_prestamos()` (opción 8).

## 6. Datos de prueba precargados

El programa arranca con **10 libros** (101 Cálculo, 102 Algoritmos, 103 Redes,
104 Bases de datos, 105 Física, 106 Química, 107 Python, 108 Estadística, 109
Administración, 110 Historia de México), **3 bibliotecarios** en la lista
circular (Ana, Luis, Marta) y **4 solicitudes iniciales** (Carlos 101
prioridad 1, Sofía 103 prioridad 3, Pedro 105 prioridad 2, Lucía 102
prioridad 3).

Al arrancar, `main()` atiende dos solicitudes y registra una devolución, así
que el menú abre con todas las operaciones ya demostrables: quedan 2
solicitudes en cola (Pedro y Lucía), 1 préstamo activo (Sofía, Redes, atendió
Luis), 1 préstamo en el historial (Carlos, Cálculo, atendió Ana) y 1 libro en
la pila pendiente de reacomodo (Cálculo).

## 7. Cumplimiento de las reglas de la evaluación

| Regla | Estado | Evidencia |
|---|---|---|
| Sin colecciones ni ordenamiento nativo | Cumplido | Verificado en el código: no se usan `[]`, `.append()`, `.pop()`, `collections.deque`, `queue.Queue`, `.sort()` ni `sorted()` para las estructuras ni el ordenamiento. La única `list` es la matriz de tamaño fijo. |
| Flujo conectado (integridad referencial) | Cumplido | Un libro pasa por Cola → Matriz → Lista Doble → Pila → Lista Simple → reporte (§3). |
| 8 a 10 registros precargados | Cumplido | 10 libros, 3 personas de personal y 4 solicitudes iniciales (§6). |
| Arquitectura modular (5 archivos) | Cumplido | `modelos.py`, `nodos.py`, `estructuras.py`, `ordenamiento.py`, `main.py` (§4). |
| Al menos 2 algoritmos distintos | Cumplido | Inserción y Quicksort (§5). |
| Ordenar por al menos 2 criterios | Cumplido | Por ID de libro y por prioridad (con antigüedad como desempate). |
| Menú con manejo de excepciones | Cumplido | `try/except` en `main()` para `EstructuraVacia`, `EstructuraLlena`, `PosicionInvalida`, `LibroNoDisponible` y `ValueError`. |
| Validación de límites y vacío/lleno | Cumplido | Matriz valida posiciones; Cola y Pila controlan underflow y overflow con excepciones. |

### Mejora propuesta (opcional, antes de la sustentación)

Para cubrir al pie de la letra la especificación de la Lista Simple
("inserción inicio/final, búsqueda por clave"), se propone agregar a
`ListaSimple` en `estructuras.py`:

```python
def insertar_inicio(self, dato):
    nuevo = NodoSimple(dato, self.cabeza)
    self.cabeza = nuevo
    if self.cola is None:
        self.cola = nuevo
    self._tamano += 1

def buscar(self, criterio):
    actual = self.cabeza
    while actual is not None:
        if criterio(actual.dato):
            return actual.dato
        actual = actual.siguiente
    return None
```

Hoy la búsqueda por clave en el historial se hace recorriendo la lista con
`for dato in lista`, que funciona, pero estos dos métodos dejan la clase
completa según la especificación.

## 8. Declaración de uso de IA

Se utilizó inteligencia artificial como apoyo para proponer y mejorar la idea
del proyecto, maquetar dónde va cada algoritmo dentro del flujo y redactar
este documento (incluidas las tablas y el diagrama del §3). La implementación
del código de la carpeta `Biblioteca` es trabajo de la bina. Ningún algoritmo
ni estructura fue generado por la IA: el código fue escrito y probado por el
equipo.

## 9. Referencias

- García Romero, N. (docente). *Evaluación Final 3 — Estructura de Datos*.
  UTXJ, diciembre de 2026. (Documento de la evaluación: descripción del
  proyecto, requerimientos técnicos, reglas y rúbrica.)
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. y Stein, C. *Introduction
  to Algorithms*. MIT Press. (Algoritmos de ordenación por inserción y
  quicksort.)
- Python Software Foundation. *Documentación oficial de Python*.
  https://docs.python.org/3/ (Referencia del lenguaje.)
