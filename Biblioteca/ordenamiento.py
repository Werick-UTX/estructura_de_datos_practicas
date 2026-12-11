"""Algoritmos de ordenamiento propios. No usan sort() ni sorted()."""
from estructuras import ListaSimple


# ---------------- CRITERIOS (modificables: cambia la clave para ordenar distinto)
def criterio_id_libro(prestamo):
    return prestamo.libro.id_libro


def criterio_prioridad(prestamo):
    # Primero prioridad 1; a igual prioridad, el préstamo más antiguo.
    return (prestamo.prioridad, prestamo.id_prestamo)


# ---------------- ALGORITMO 1: INSERCIÓN
def insercion_sort(lista, clave):
    ordenada = ListaSimple()
    for dato in lista:
        ordenada.insertar_ordenado(dato, clave)
    return ordenada


# ---------------- ALGORITMO 2: QUICKSORT
def quicksort(lista, clave):
    resultado = ListaSimple()
    if lista.tamano() <= 1:
        for dato in lista:
            resultado.insertar_final(dato)
        return resultado

    nodos = lista.nodos()
    pivote = next(nodos).dato
    valor_pivote = clave(pivote)
    menores, iguales, mayores = ListaSimple(), ListaSimple(), ListaSimple()
    for nodo in nodos:
        valor = clave(nodo.dato)
        if valor < valor_pivote:
            menores.insertar_final(nodo.dato)
        elif valor == valor_pivote:
            iguales.insertar_final(nodo.dato)
        else:
            mayores.insertar_final(nodo.dato)

    for dato in quicksort(menores, clave):
        resultado.insertar_final(dato)
    resultado.insertar_final(pivote)
    for dato in iguales:
        resultado.insertar_final(dato)
    for dato in quicksort(mayores, clave):
        resultado.insertar_final(dato)
    return resultado
