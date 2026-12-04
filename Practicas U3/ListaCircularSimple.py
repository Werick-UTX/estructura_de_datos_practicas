class NodoSimple:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class ListaCircularSimple:
    def __init__(self):
        self.cabeza = None

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if not self.cabeza:
            self.cabeza = nuevo
            nuevo.siguiente = self.cabeza  # Apunta a sí mismo
            return

        actual = self.cabeza
        while actual.siguiente != self.cabeza:
            actual = actual.siguiente

        actual.siguiente = nuevo
        nuevo.siguiente = self.cabeza  # Cierra el ciclo

    def mostrar(self):
        if not self.cabeza:
            print("Lista vacía")
            return

        elementos = []
        actual = self.cabeza
        while True:
            elementos.append(str(actual.dato))
            actual = actual.siguiente
            if actual == self.cabeza:
                break
        print(" -> ".join(elementos) + " -> (vuelve a " + str(self.cabeza.dato) + ")")


# Prueba de la lista circular
lcs = ListaCircularSimple()
for valor in [10, 20, 30]:
    lcs.insertar_final(valor)
lcs.mostrar()
