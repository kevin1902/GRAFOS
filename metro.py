from collections import deque

def ruta_minima(grafo, origen, destino):
    cola = deque([[origen]])
    visitados = {origen}
    while cola:
        camino = cola.popleft()
        nodo = camino[-1]
        if nodo == destino:
            return camino
        for vecino in grafo.get(nodo, []):
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append(camino + [vecino])
    return None


metro = {
    "Portal Norte":  ["Toberín"],
    "Toberín":       ["Portal Norte", "Calle 142"],
    "Calle 142":     ["Toberín", "Calle 127"],
    "Calle 127":     ["Calle 142", "Pepe Sierra", "Alcalá"],
    "Pepe Sierra":   ["Calle 127", "Niza"],
    "Alcalá":        ["Calle 127", "Calle 100"],
    "Niza":          ["Pepe Sierra", "Calle 100"],
    "Calle 100":     ["Alcalá", "Niza", "Virrey"],
    "Virrey":        ["Calle 100", "Centro"],
    "Centro":        ["Virrey", "Portal Sur"],
    "Portal Sur":    ["Centro"],
}


print(ruta_minima(metro, "Portal Norte", "Centro"))
