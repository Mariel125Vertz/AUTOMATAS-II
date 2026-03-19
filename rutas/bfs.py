from .arbol import Nodo

def buscar_solución_BFS(conexiones, estado_inicial, solucion):
    nodos_visitados = []
    nodos_frontera = []

    nodoInicial = Nodo(estado_inicial)
    nodos_frontera.append(nodoInicial)

    while len(nodos_frontera) != 0:
        nodo = nodos_frontera.pop(0)
        nodos_visitados.append(nodo)

        if nodo.get_datos() == solucion:
            return nodo

        for un_hijo in conexiones.get(nodo.get_datos(), []):
            hijo = Nodo(un_hijo)

            if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                hijo.set_padre(nodo)  # 🔥 clave
                nodos_frontera.append(hijo)

    return None