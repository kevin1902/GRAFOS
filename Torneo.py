class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


class BST:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        self.raiz = self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        if nodo is None:
            return Nodo(valor)
        if valor < nodo.valor:
            nodo.izquierda = self._insertar(nodo.izquierda, valor)
        elif valor > nodo.valor:
            nodo.derecha = self._insertar(nodo.derecha, valor)
        return nodo

    def minimo(self):
        nodo = self.raiz
        while nodo.izquierda:
            nodo = nodo.izquierda
        return nodo.valor

    def maximo(self):
        nodo = self.raiz
        while nodo.derecha:
            nodo = nodo.derecha
        return nodo.valor

    def top_n(self, n):
        resultado = []
        self._reverse_inorder(self.raiz, n, resultado)
        return resultado

    def _reverse_inorder(self, nodo, n, resultado):
        if nodo is None or len(resultado) >= n:
            return
        self._reverse_inorder(nodo.derecha, n, resultado)
        if len(resultado) < n:
            resultado.append(nodo.valor)
        self._reverse_inorder(nodo.izquierda, n, resultado)


# Prueba:
torneo = BST()
puntos = [3200, 4100, 1800, 5000, 2700, 3900, 4600]
for p in puntos:
    torneo.insertar(p)

print("Mínimo:", torneo.minimo())     
print("Máximo:", torneo.maximo())     
print("Top 3:", torneo.top_n(3))      