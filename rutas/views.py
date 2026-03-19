from django.shortcuts import render
from .bfs import buscar_solución_BFS

def index(request):
    resultado = None

    if request.method == "POST":
        inicio = request.POST.get("inicio")
        destino = request.POST.get("destino")

        conexiones = {
            'Jilotepec': {'Celaya', 'CDMX', 'Queretaro'},
            'Sonora': {'Zacatecas', 'Sinaloa'},
            'Guanajuato': {'Aguascalientes'},
            'Oaxaca': {'Queretaro'},
            'Sinaloa': {'Celaya', 'Sonora', 'Jilotepec'},
            'Queretaro': {'Tamaulipas', 'Zacatecas', 'Sinaloa', 'Jilotepec','Oaxaca'},
            'Celaya': {'Jilotepec','Sinaloa'},
            'Zacatecas': {'Sonora', 'Monterrey', 'Queretaro'},
            'Monterrey': {'Zacatecas', 'Sinaloa'},
            'Tamaulipas': {'Queretaro'}
        }

        nodo_solucion = buscar_solución_BFS(conexiones, inicio, destino)

        if nodo_solucion:
            ruta = []
            nodo = nodo_solucion

            while nodo.get_padre() != None:
                ruta.append(nodo.get_datos())
                nodo = nodo.get_padre()

            ruta.append(inicio)
            ruta.reverse()
            resultado = " → ".join(ruta)
        else:
            resultado = "SIN RUTA"

    return render(request, "index.html", {"resultado": resultado})