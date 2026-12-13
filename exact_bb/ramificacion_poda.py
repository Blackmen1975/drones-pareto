"""Enfoque 1: Branch and Bound (fichero «Tema 4», apartado 4.4)."""
import math
import time

from common.geometria import distancia, tramo_valido
from geo_heuristic.visibilidad import resolver as heuristica
from metaheuristic.recocido import coste


def resolver(inst, alfa=0.5, limite_segundos=10):
    """Devuelve (mejor_ruta, es_optima). es_optima=False si se acabó el tiempo."""
    pos = {d["id"]: (d["x"], d["y"]) for d in inst["destinos"]}
    riesgo = {d["id"]: d["riesgo"] for d in inst["destinos"]}
    hub = (inst["hub"]["x"], inst["hub"]["y"])
    zonas = inst["no_fly"]
    N = len(pos)

    # Mejor solución conocida al empezar: la mejor de la heurística (cota superior)
    estado = {"ruta": None, "coste": math.inf, "optima": True}
    for a in [0, 0.25, 0.5, 0.75, 1]:
        r = heuristica(inst, a)
        c = coste(inst, r, alfa)
        if c < estado["coste"]:
            estado["ruta"], estado["coste"] = r, c

    inicio = time.process_time()

    def explorar(parcial, actual, r_actual, c_parcial):
        if time.process_time() - inicio > limite_segundos:
            estado["optima"] = False                      # ya no podemos garantizar el óptimo
            return
        if len(parcial) == N:                          # ruta completa: ¿mejora?
            c = coste(inst, parcial, alfa)
            if c < estado["coste"]:
                estado["ruta"], estado["coste"] = parcial[:], c
            return
        pendientes = [i for i in pos if i not in parcial]
        pendientes.sort(key=lambda i: distancia(actual, pos[i]))   # primero los cercanos
        for i in pendientes:
            if not tramo_valido(actual, pos[i], zonas):
                continue                               # cruza zona prohibida
            d = distancia(actual, pos[i])
            c = c_parcial + alfa * d + (1 - alfa) * d * (r_actual + riesgo[i]) / 2
            cota = c + alfa * distancia(pos[i], hub)   # optimista: volver recto al hub
            if cota >= estado["coste"]:
                continue                                    # PODA: esta rama no puede ganar
            explorar(parcial + [i], pos[i], riesgo[i], c_parcial + d * (r_actual + riesgo[i]) / 2)

    explorar([], hub, 0, 0)
    return estado["ruta"], estado["optima"]