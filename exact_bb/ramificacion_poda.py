"""Enfoque 1: Branch and Bound (fichero «Tema 4», apartado 4.4: ramificación y poda).

Exacto: explora el árbol de rutas parciales y PODA cuando una cota demuestra que
la rama no puede mejorar la mejor solución encontrada. Exponencial en el peor caso
(TSP es NP-difícil), por eso lleva un límite de tiempo para N grande.
"""
import time


def resolver(inst, alfa=0.5, limite_segundos=60):
    """Devuelve (mejor_ruta, es_optima). es_optima=False si se agotó el tiempo.

    Pseudocódigo (búsqueda en profundidad con poda):
        mejor := ruta de geo_heuristic (buena cota superior inicial) ; coste_mejor := coste(mejor)
        FUNCIÓN explorar(parcial, coste_parcial):
            SI se pasó el tiempo: marcar no óptima ; VOLVER
            SI parcial contiene todos: cerrar al hub ; SI coste < coste_mejor: actualizar ; VOLVER
            PARA cada destino d no visitado, ordenado por cercanía:
                SI NO tramo_valido(último, d): CONTINUAR       # restricción no-fly
                c := coste_parcial + coste(último, d)
                cota := c + COTA_INFERIOR(lo que falta)       # p. ej. suma de la arista más barata
                                                              # que sale de cada destino pendiente
                SI cota >= coste_mejor: CONTINUAR             # <-- PODA
                explorar(parcial + [d], c)
    Justificación para la memoria: la cota debe ser optimista (no sobreestimar)
    para que la poda no descarte la solución óptima.
    """
    raise NotImplementedError
