# ----------------------------------------------------------------------
# Arboles.py - Tipos de arboles
# 1. Arbol general (n-ario)
# 2. Arbol binario
# 3. Arbol binario de busqueda (BST)
# 4. Arbol AVL (autobalanceado)
# 5. Monticulo (Heap - Min-Heap / Max-Heap)
# 6. Arbol de prefijos (Trie)
# ----------------------------------------------------------------------

# 1. Arbol general (n-ario)
# Cada nodo puede tener cero o mas hijos. Es util para representar
# jerarquias como carpetas de archivos o estructuras organizacionales.
class NodoGeneral:
    def __init__(self, dato):
        self.dato = dato
        self.hijos = []

    def agregar_hijo(self, hijo):
        self.hijos.append(hijo)


print("--- 1. Arbol general (n-ario) ---")
raiz = NodoGeneral("Documentos")
escuela = NodoGeneral("Escuela")
escuela.agregar_hijo(NodoGeneral("Estructura_Datos.pdf"))
raiz.agregar_hijo(escuela)
raiz.agregar_hijo(NodoGeneral("Fotos"))

print(raiz.dato, "->", [h.dato for h in raiz.hijos])


# 2. Arbol binario
# Cada nodo tiene como maximo dos hijos: uno izquierdo y uno derecho.
# Sirve como base para estructuras mas especializadas.
class NodoBinario:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None


print("--- 2. Arbol binario ---")
raiz = NodoBinario(1)
raiz.izq = NodoBinario(2)
raiz.der = NodoBinario(3)
raiz.izq.izq = NodoBinario(4)

print("Raiz:", raiz.valor, "| Izq:", raiz.izq.valor, "| Der:", raiz.der.valor)


# 3. Arbol binario de busqueda (BST)
# Es un arbol binario ordenado: para cada nodo, todos los valores del
# subarbol izquierdo son menores y los del subarbol derecho son
# mayores. Facilita busquedas rapidas en promedio.
class NodoBST:
    def __init__(self, clave):
        self.clave = clave
        self.izq = None
        self.der = None


def insertar(raiz, clave):
    if raiz is None:
        return NodoBST(clave)
    if clave < raiz.clave:
        raiz.izq = insertar(raiz.izq, clave)
    elif clave > raiz.clave:
        raiz.der = insertar(raiz.der, clave)
    return raiz


def buscar(raiz, clave):
    if raiz is None or raiz.clave == clave:
        return raiz is not None
    return buscar(raiz.izq, clave) if clave < raiz.clave else buscar(raiz.der, clave)


print("--- 3. Arbol binario de busqueda (BST) ---")
arbol = None
for n in [50, 30, 70, 20, 40]:
    arbol = insertar(arbol, n)

print("¿Existe 40?:", buscar(arbol, 40))
print("¿Existe 90?:", buscar(arbol, 90))


# 4. Arbol AVL (autobalanceado)
# Es un arbol binario de busqueda donde la diferencia de altura entre
# los subarboles izquierdo y derecho de cualquier nodo es como maximo
# 1. Mantiene las operaciones en tiempo logaritmico incluso en el
# peor caso.
class NodoAVL:
    def __init__(self, clave):
        self.clave = clave
        self.izq = None
        self.der = None
        self.altura = 1


def altura(nodo):
    return nodo.altura if nodo else 0


def balance(nodo):
    return altura(nodo.izq) - altura(nodo.der) if nodo else 0


def rotar_derecha(y):
    x = y.izq
    t2 = x.der
    x.der = y
    y.izq = t2
    y.altura = 1 + max(altura(y.izq), altura(y.der))
    x.altura = 1 + max(altura(x.izq), altura(x.der))
    return x


def rotar_izquierda(x):
    y = x.der
    t2 = y.izq
    y.izq = x
    x.der = t2
    x.altura = 1 + max(altura(x.izq), altura(x.der))
    y.altura = 1 + max(altura(y.izq), altura(y.der))
    return y


def insertar_avl(nodo, clave):
    if not nodo:
        return NodoAVL(clave)
    if clave < nodo.clave:
        nodo.izq = insertar_avl(nodo.izq, clave)
    else:
        nodo.der = insertar_avl(nodo.der, clave)

    nodo.altura = 1 + max(altura(nodo.izq), altura(nodo.der))
    fb = balance(nodo)

    if fb > 1 and clave < nodo.izq.clave:
        return rotar_derecha(nodo)
    if fb < -1 and clave > nodo.der.clave:
        return rotar_izquierda(nodo)
    if fb > 1 and clave > nodo.izq.clave:
        nodo.izq = rotar_izquierda(nodo.izq)
        return rotar_derecha(nodo)
    if fb < -1 and clave < nodo.der.clave:
        nodo.der = rotar_derecha(nodo.der)
        return rotar_izquierda(nodo)
    return nodo


print("--- 4. Arbol AVL (autobalanceado) ---")
raiz_avl = None
for v in [10, 20, 30, 40, 50, 25]:
    raiz_avl = insertar_avl(raiz_avl, v)

print("Nueva raiz balanceada:", raiz_avl.clave, "| Altura:", raiz_avl.altura)


# 5. Monticulo (Heap - Min-Heap / Max-Heap)
# Es un arbol binario completo donde cada padre es menor o igual que
# sus hijos (Min-Heap) o mayor o igual (Max-Heap). Se usa mucho para
# colas de prioridad.
import heapq

print("--- 5. Monticulo (Heap) ---")
min_heap = []
for num in [15, 5, 20, 1, 10]:
    heapq.heappush(min_heap, num)

print("Elemento menor (raiz):", min_heap[0])
print("Extraer menor:", heapq.heappop(min_heap))
print("Heap restante:", min_heap)


# 6. Arbol de prefijos (Trie)
# Estructura en forma de arbol usada para almacenar cadenas de
# caracteres donde cada arista representa un caracter. Permite
# busquedas por prefijo o autocompletado de forma muy eficiente.
class NodoTrie:
    def __init__(self):
        self.hijos = {}
        self.fin_palabra = False


class Trie:
    def __init__(self):
        self.raiz = NodoTrie()

    def insertar(self, palabra):
        actual = self.raiz
        for ch in palabra:
            actual = actual.hijos.setdefault(ch, NodoTrie())
        actual.fin_palabra = True

    def buscar(self, palabra):
        actual = self.raiz
        for ch in palabra:
            if ch not in actual.hijos:
                return False
            actual = actual.hijos[ch]
        return actual.fin_palabra


print("--- 6. Arbol de prefijos (Trie) ---")
trie = Trie()
trie.insertar("arbol")
trie.insertar("archivo")

print("¿Esta 'arbol'?:", trie.buscar("arbol"))
print("¿Esta 'arb'?:", trie.buscar("arb"))
