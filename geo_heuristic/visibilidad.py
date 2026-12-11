"""Enfoque 2: heurística geométrica basada en visibilidad (Tema 7).

Idea: desde el punto actual, ir al destino no visitado MÁS CERCANO que se «vea»
(tramo_valido == True). Rápido (≈ O(N² · lados)) pero no garantiza el óptimo.
"""


def resolver(inst, alfa=0.5):
    """Devuelve una ruta (lista de ids).

    alfa pondera los objetivos para obtener varias soluciones distintas:
        coste(a, b) = alfa * distancia + (1 - alfa) * riesgo_normalizado
    Pseudocódigo:
        actual := hub ; pendientes := todos los destinos ; ruta := []
        MIENTRAS pendientes:
            candidatos := [d en pendientes SI tramo_valido(actual, d)]
            SI candidatos vacío: (decide: ¿desvío por un vértice de polígono? ¿aceptar el mejor inválido?)
            elegido := candidato de menor coste(actual, d)
            añadir a ruta ; quitar de pendientes ; actual := elegido
        DEVOLVER ruta
    """
    raise NotImplementedError
