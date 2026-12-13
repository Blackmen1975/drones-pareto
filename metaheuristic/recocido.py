"""Enfoque 3: recocido simulado (fichero «Tema 8», apartado 8.5)."""
import math
import random

from common.modelo import evaluar_ruta
from geo_heuristic.visibilidad import resolver as ruta_inicial


def coste(inst, ruta, alfa):
    """Un solo número para comparar rutas. Ruta inválida = coste infinito."""
    r = evaluar_ruta(inst, ruta)
    if r is None:
        return math.inf
    dist, riesgo, recargas = r
    return alfa * dist + (1 - alfa) * riesgo + 50 * recargas


def resolver(inst, alfa=0.5, T0=100.0, enfriamiento=0.995, iters=5000, semilla=None):
    rng = random.Random(semilla)
    S = ruta_inicial(inst, 1)          # punto de partida: el vecino visible
    cS = coste(inst, S, alfa)
    mejor, c_mejor = S[:], cS
    T = T0
    for _ in range(iters):
        i, j = sorted(rng.sample(range(len(S)), 2))      # dos posiciones al azar
        S2 = S[:i] + S[i:j + 1][::-1] + S[j + 1:]        # da la vuelta al trozo i..j
        c2 = coste(inst, S2, alfa)
        delta = c2 - cS
        if delta < 0 or (c2 < math.inf and rng.random() < math.exp(-delta / T)):
            S, cS = S2, c2
            if cS < c_mejor:
                mejor, c_mejor = S[:], cS
        T = T * enfriamiento
    return mejor
