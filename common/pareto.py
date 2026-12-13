"""Frontera de Pareto, hipervolumen y diversidad (fichero «Tema 5», Entrenamientos 1 y 4)."""
from common.geometria import distancia

def domina(a, b):
    """True si a domina a b (todo minimizar): a <= b en todo y a < b en alguno."""
    todos_no_peor = all(x <= y for x, y in zip(a, b))
    alguno_mejor = any(x < y for x, y in zip(a, b))
    return todos_no_peor and alguno_mejor


def frente_pareto(soluciones):
    """Devuelve solo las no dominadas. soluciones = lista de tuplas (f1, f2, ...).

    PARA cada s: SI ninguna otra t domina a s: guardar s
    """
    frente = []
    for s in soluciones:
        dominada = any(domina(t, s) for t in soluciones)
        if not dominada:
            frente.append(s)
    return frente


def hipervolumen_2d(frente, ref):
    """Área dominada por el frente respecto a un punto de referencia ref=(r1, r2) PEOR que todos.

    Ordena el frente por f1 creciente y suma rectángulos:
        area := 0 ; f2_anterior := ref[1]
        PARA (f1, f2) en frente ordenado: area += (ref[0] - f1) * (f2_anterior - f2) ; f2_anterior := f2
    Usa el MISMO ref para todas las técnicas de una instancia.
    """
    area = 0
    f2_anterior = ref[1]
    for f1, f2 in sorted(frente):
        ancho = ref[0] - f1
        alto = f2_anterior - f2
        area = area + ancho * alto
        f2_anterior = f2
    return area


def diversidad(frente):
    """Distancia media entre soluciones consecutivas del frente (ordenado por f1)."""
    puntos = sorted(frente)
    if len(puntos) < 2:
        return 0
    total = 0
    for i in range(len(puntos) - 1):
        total = total + distancia(puntos[i], puntos[i + 1])
    return total / (len(puntos) - 1)
