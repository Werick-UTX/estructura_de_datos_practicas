"""Estructuras construidas con nodos propios.

Solo la Matriz usa list de Python (arreglo de tamaño fijo).
"""
from nodos import NodoSimple, NodoDoble


class EstructuraVacia(Exception):
    """Underflow."""


class EstructuraLlena(Exception):
    """Overflow."""


class PosicionInvalida(Exception):
    """Acceso fuera de la matriz o a una celda ocupada/vacía."""


# ---------------------------------------------------------------- MATRIZ
class Matriz:
    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        self.datos = [[None] * columnas for _ in range(filas)]

    def _validar(self, f, c):
        if not (0 <= f < self.filas and 0 <= c < self.columnas):
            raise PosicionInvalida(f"Posición ({f}, {c}) fuera de la matriz")

    def colocar(self, f, c, valor):
        self._validar(f, c)
        if self.datos[f][c] is not None:
            raise PosicionInvalida(f"La celda ({f}, {c}) ya está ocupada")
        self.datos[f][c] = valor

    def obtener(self, f, c):
        self._validar(f, c)
        return self.datos[f][c]

    def liberar(self, f, c):
        self._validar(f, c)
        valor = self.datos[f][c]
        if valor is None:
            raise PosicionInvalida(f"La celda ({f}, {c}) ya está vacía")
        self.datos[f][c] = None
        return valor

    def primera_libre(self):
        for f in range(self.filas):
            for c in range(self.columnas):
                if self.datos[f][c] is None:
                    return (f, c)
        return None

    def buscar(self, criterio):
        for f in range(self.filas):
            for c in range(self.columnas):
                valor = self.datos[f][c]
                if valor is not None and criterio(valor):
                    return (f, c, valor)
        return None


# ---------------------------------------------------------- LISTA SIMPLE
class ListaSimple:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self._tamano = 0

    def tamano(self):
        return self._tamano

    def __iter__(self):
        actual = self.cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente

    def nodos(self):
        actual = self.cabeza
        while actual is not None:
            yield actual
            actual = actual.siguiente

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if self.cola is None:
            self.cabeza = nuevo
        else:
            self.cola.siguiente = nuevo
        self.cola = nuevo
        self._tamano += 1

    def insertar_ordenado(self, dato, clave):
        """Inserta en orden ascendente según clave(dato)."""
        valor = clave(dato)
        if self.cabeza is None or valor < clave(self.cabeza.dato):
            self.cabeza = NodoSimple(dato, self.cabeza)
            if self.cola is None:
                self.cola = self.cabeza
        else:
            anterior = self.cabeza
            while anterior.siguiente is not None and clave(anterior.siguiente.dato) <= valor:
                anterior = anterior.siguiente
            anterior.siguiente = NodoSimple(dato, anterior.siguiente)
            if anterior.siguiente.siguiente is None:
                self.cola = anterior.siguiente
        self._tamano += 1


# ------------------------------------------------------- LISTA DOBLE
class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None

    def insertar_final(self, dato):
        nuevo = NodoDoble(dato, None, self.cola)
        if self.cola is None:
            self.cabeza = nuevo
        else:
            self.cola.siguiente = nuevo
        self.cola = nuevo

    def buscar_nodo(self, criterio):
        actual = self.cabeza
        while actual is not None:
            if criterio(actual.dato):
                return actual
            actual = actual.siguiente
        return None

    def eliminar_nodo(self, nodo):
        """Quita un nodo en cualquier posición: inicio, medio o final."""
        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            self.cabeza = nodo.siguiente
        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior
        else:
            self.cola = nodo.anterior
        return nodo.dato

    def recorrer(self):
        actual = self.cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente


# -------------------------------------------------------- LISTA CIRCULAR
class ListaCircular:
    """El último nodo apunta al primero; 'turno' es el puntero móvil."""

    def __init__(self):
        self.turno = None

    def insertar(self, dato):
        nuevo = NodoSimple(dato)
        if self.turno is None:
            nuevo.siguiente = nuevo
            self.turno = nuevo
        else:
            ultimo = self.turno
            while ultimo.siguiente is not self.turno:
                ultimo = ultimo.siguiente
            ultimo.siguiente = nuevo
            nuevo.siguiente = self.turno

    def actual(self):
        if self.turno is None:
            raise EstructuraVacia("No hay personal en la lista circular")
        return self.turno.dato

    def avanzar(self):
        if self.turno is None:
            raise EstructuraVacia("No hay personal en la lista circular")
        self.turno = self.turno.siguiente


# ------------------------------------------------------------- PILA (LIFO)
class Pila:
    def __init__(self, capacidad):
        self.tope = None
        self.capacidad = capacidad
        self._tamano = 0

    def is_empty(self):
        return self.tope is None

    def is_full(self):
        return self._tamano >= self.capacidad

    def push(self, dato):
        if self.is_full():
            raise EstructuraLlena("Overflow: la pila está llena")
        self.tope = NodoSimple(dato, self.tope)
        self._tamano += 1

    def pop(self):
        if self.is_empty():
            raise EstructuraVacia("Underflow: la pila está vacía")
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        self._tamano -= 1
        return dato

    def peek(self):
        if self.is_empty():
            raise EstructuraVacia("La pila está vacía")
        return self.tope.dato


# ------------------------------------------------------------- COLA (FIFO)
class Cola:
    def __init__(self, capacidad):
        self.frente = None
        self.final = None
        self.capacidad = capacidad
        self._tamano = 0

    def is_empty(self):
        return self.frente is None

    def is_full(self):
        return self._tamano >= self.capacidad

    def enqueue(self, dato):
        if self.is_full():
            raise EstructuraLlena("Overflow: la cola está llena")
        nuevo = NodoSimple(dato)
        if self.final is None:
            self.frente = nuevo
        else:
            self.final.siguiente = nuevo
        self.final = nuevo
        self._tamano += 1

    def dequeue(self):
        if self.is_empty():
            raise EstructuraVacia("Underflow: la cola está vacía")
        nodo = self.frente
        self.frente = nodo.siguiente
        if self.frente is None:
            self.final = None
        self._tamano -= 1
        return nodo.dato

    def peek(self):
        if self.is_empty():
            raise EstructuraVacia("La cola está vacía")
        return self.frente.dato

    def recorrer(self):
        actual = self.frente
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente
