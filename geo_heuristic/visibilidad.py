"""Enfoque 2: heurística geométrica basada en visibilidad (Tema 7).

Idea: desde el punto actual, ir al destino no visitado MÁS CERCANO que se «vea»
(tramo_valido == True). Rápido (≈ O(N² · lados)) pero no garantiza el óptimo.
"""


from common.geometria import distancia, tramo_valido


def resolver(inst, alfa=0.5):
    """Vecino más cercano con visibilidad. alfa=1 solo distancia; alfa=0 prima el riesgo."""
    pos = {d["id"]: (d["x"], d["y"]) for d in inst["destinos"]}
    riesgo = {d["id"]: d["riesgo"] for d in inst["destinos"]}
    actual = (inst["hub"]["x"], inst["hub"]["y"])
    riesgo_actual = 0
    pendientes = set(pos)
    ruta = []
    while pendientes:
        candidatos = [i for i in pendientes if tramo_valido(actual, pos[i], inst["no_fly"])]
        if not candidatos:              # nadie visible: elige igualmente (la ruta podrá salir inválida)
            candidatos = list(pendientes)

        def coste(i):
            d = distancia(actual, pos[i])
            return d * (alfa + (1 - alfa) * (riesgo_actual + riesgo[i]) / 2)

        elegido = min(candidatos, key=coste)
        ruta.append(elegido)
        pendientes.remove(elegido)
        actual = pos[elegido]
        riesgo_actual = riesgo[elegido]
    return ruta
