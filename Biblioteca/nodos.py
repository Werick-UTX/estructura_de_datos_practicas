"""Nodos: unidad básica de memoria dinámica."""


class NodoSimple:
    def __init__(self, dato, siguiente=None):
        self.dato = dato
        self.siguiente = siguiente


class NodoDoble:
    def __init__(self, dato, siguiente=None, anterior=None):
        self.dato = dato
        self.siguiente = siguiente
        self.anterior = anterior
