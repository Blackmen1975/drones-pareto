"""Frontera de Pareto, hipervolumen y diversidad (fichero «Tema 5», Entrenamientos 1 y 4)."""


def domina(a, b):
    """True si a domina a b (todo minimizar): a <= b en todo y a < b en alguno."""
    raise NotImplementedError


def frente_pareto(soluciones):
    """Devuelve solo las no dominadas. soluciones = lista de tuplas (f1, f2, ...).

    PARA cada s: SI ninguna otra t domina a s: guardar s
    """
    raise NotImplementedError


def hipervolumen_2d(frente, ref):
    """Área dominada por el frente respecto a un punto de referencia ref=(r1, r2) PEOR que todos.

    Ordena el frente por f1 creciente y suma rectángulos:
        area := 0 ; f2_anterior := ref[1]
        PARA (f1, f2) en frente ordenado: area += (ref[0] - f1) * (f2_anterior - f2) ; f2_anterior := f2
    Usa el MISMO ref para todas las técnicas de una instancia.
    """
    raise NotImplementedError


def diversidad(frente):
    """Distancia media entre soluciones consecutivas del frente (ordenado por f1)."""
    raise NotImplementedError
