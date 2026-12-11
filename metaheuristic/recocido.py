"""Enfoque 3: simulated annealing (fichero «Tema 8», apartado 8.5).

Parte de una ruta (p. ej. la de geo_heuristic) y la mejora con cambios pequeños.
"""
import random


def resolver(inst, alfa=0.5, T0=100.0, enfriamiento=0.995, iters=20000, semilla=None):
    """Devuelve la mejor ruta encontrada.

    Pseudocódigo:
        rng := random.Random(semilla)
        S := ruta inicial ; mejor := S ; T := T0
        REPETIR iters veces:
            S2 := vecino(S)            # p. ej. invertir un tramo aleatorio (movimiento 2-opt)
            Δ := coste(S2) - coste(S)  # coste = alfa*dist + (1-alfa)*riesgo (+ penalización si inválida)
            SI Δ < 0 o rng.random() < exp(-Δ / T): S := S2
            SI coste(S) < coste(mejor): mejor := S
            T := T * enfriamiento
        DEVOLVER mejor
    Usa una semilla distinta en cada una de las 5 réplicas (robustez estocástica).
    """
    raise NotImplementedError
