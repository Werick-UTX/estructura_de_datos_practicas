"""Biblioteca universitaria - versión mínima.

Flujo: Cola (solicitud) -> Matriz (estante) -> Lista doble (préstamo)
       -> Pila (reacomodo al devolver) -> Lista simple (historial) -> reportes.
La Lista circular asigna qué bibliotecario atiende cada préstamo.
"""
from modelos import Libro, Solicitud, Prestamo
from estructuras import (Matriz, ListaSimple, ListaDoble, ListaCircular, Pila, Cola,
                         EstructuraVacia, EstructuraLlena, PosicionInvalida)
from ordenamiento import insercion_sort, quicksort, criterio_id_libro, criterio_prioridad

# ============ CONFIGURACIÓN (MODIFICABLE) ============
FILAS = 3                    # filas de estantes
COLUMNAS = 5                 # repisas por fila
MAX_COLA = 5                 # solicitudes en espera
MAX_PILA = 5                 # libros pendientes de reacomodo
PERSONAL = ("Ana", "Luis", "Marta")
LIBROS = (
    (101, "Cálculo"),
    (102, "Algoritmos"),
    (103, "Redes"),
    (104, "Bases de datos"),
    (105, "Física"),
    (106, "Química"),
    (107, "Python"),
    (108, "Estadística"),
    (109, "Administración"),
    (110, "Historia de México"),
)
SOLICITUDES_INICIALES = (
    ("Carlos", 101, 1),
    ("Sofía", 103, 3),
    ("Pedro", 105, 2),
    ("Lucía", 102, 3),
)
# =====================================================


class LibroNoDisponible(Exception):
    pass


class Biblioteca:
    def __init__(self):
        self.estantes = Matriz(FILAS, COLUMNAS)
        self.cola = Cola(MAX_COLA)
        self.prestamos = ListaDoble()
        self.historial = ListaSimple()
        self.pila = Pila(MAX_PILA)
        self.personal = ListaCircular()
        self.siguiente_id = 1

        for nombre in PERSONAL:
            self.personal.insertar(nombre)
        for id_libro, titulo in LIBROS:
            self.agregar_libro(Libro(id_libro, titulo))

    def agregar_libro(self, libro):
        pos = self.estantes.primera_libre()
        if pos is None:
            raise EstructuraLlena("No hay espacio en los estantes")
        self.estantes.colocar(pos[0], pos[1], libro)

    def solicitar(self, usuario, id_libro, prioridad):
        self.cola.enqueue(Solicitud(usuario, id_libro, prioridad))

    def atender(self):
        """Saca el libro del estante y crea el préstamo. Si no hay libro, la solicitud se queda en cola."""
        sol = self.cola.peek()
        encontrado = self.estantes.buscar(lambda libro: libro.id_libro == sol.id_libro)
        if encontrado is None:
            raise LibroNoDisponible(f"El libro {sol.id_libro} no está en los estantes")
        f, c, libro = encontrado
        self.estantes.liberar(f, c)
        self.cola.dequeue()

        atiende = self.personal.actual()
        self.personal.avanzar()
        prestamo = Prestamo(self.siguiente_id, sol.usuario, libro, sol.prioridad, atiende)
        self.siguiente_id += 1
        self.prestamos.insertar_final(prestamo)
        return prestamo

    def devolver(self, id_prestamo):
        if self.pila.is_full():
            raise EstructuraLlena("Reacomoda algún libro antes de devolver otro")
        nodo = self.prestamos.buscar_nodo(lambda p: p.id_prestamo == id_prestamo)
        if nodo is None:
            raise ValueError(f"No existe el préstamo #{id_prestamo}")
        prestamo = self.prestamos.eliminar_nodo(nodo)
        self.pila.push(prestamo.libro)
        self.historial.insertar_final(prestamo)
        return prestamo

    def reacomodar(self):
        pos = self.estantes.primera_libre()
        if pos is None:
            raise EstructuraLlena("No hay espacio libre en los estantes")
        libro = self.pila.pop()
        self.estantes.colocar(pos[0], pos[1], libro)
        return libro, pos

    def reporte_historial(self):
        return insercion_sort(self.historial, criterio_id_libro)

    def reporte_prestamos(self):
        copia = ListaSimple()
        for prestamo in self.prestamos.recorrer():
            copia.insertar_final(prestamo)
        return quicksort(copia, criterio_prioridad)


def mostrar(titulo, elementos):
    print(f"\n--- {titulo} ---")
    hay = False
    for elemento in elementos:
        print(f"  {elemento}")
        hay = True
    if not hay:
        print("  (vacío)")


def mostrar_estantes(biblio):
    m = biblio.estantes
    for f in range(m.filas):
        linea = f"Nivel {f + 1}: "
        for c in range(m.columnas):
            libro = m.obtener(f, c)
            linea += f"{str(libro.id_libro) if libro else '----':<6}"
        print(linea)


MENU = """
===== BIBLIOTECA =====
1. Solicitar préstamo (cola)
2. Atender siguiente solicitud
3. Registrar devolución
4. Reacomodar último libro devuelto (pila)
5. Ver estantes (matriz)
6. Ver préstamos activos
7. Reporte historial por ID (inserción)
8. Reporte préstamos por prioridad (quicksort)
0. Salir
======================"""


def main():
    biblio = Biblioteca()
    for usuario, id_libro, prioridad in SOLICITUDES_INICIALES:
        biblio.solicitar(usuario, id_libro, prioridad)
    biblio.atender()
    biblio.atender()
    biblio.devolver(1)
    print("Datos de prueba cargados: libros, personal y solicitudes.")

    while True:
        print(MENU)
        opcion = input("Opción: ").strip()
        try:
            if opcion == "1":
                usuario = input("Usuario: ").strip()
                id_libro = int(input("ID del libro: "))
                prioridad = int(input("Prioridad (1=docente, 2=posgrado, 3=general): "))
                biblio.solicitar(usuario, id_libro, prioridad)
                print("Solicitud en cola.")
            elif opcion == "2":
                print(f"Préstamo creado: {biblio.atender()}")
            elif opcion == "3":
                prestamo = biblio.devolver(int(input("ID del préstamo: ")))
                print(f"Devuelto: {prestamo.libro}")
            elif opcion == "4":
                libro, pos = biblio.reacomodar()
                print(f"{libro} colocado en nivel {pos[0] + 1}, repisa {pos[1] + 1}")
            elif opcion == "5":
                mostrar_estantes(biblio)
            elif opcion == "6":
                mostrar("Préstamos activos", biblio.prestamos.recorrer())
            elif opcion == "7":
                mostrar("Historial por ID", biblio.reporte_historial())
            elif opcion == "8":
                mostrar("Préstamos por prioridad", biblio.reporte_prestamos())
            elif opcion == "0":
                print("Hasta luego.")
                break
            else:
                print("Opción no válida.")
        except (EstructuraVacia, EstructuraLlena, PosicionInvalida,
                LibroNoDisponible, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
