"""Funciones geometricas (Tema 7 del enunciado = fichero «Tema 5», apartados 5.2, 5.5 y 5.7).

Las usan las TRES carpetas. Escríbelas y pruébalas primero.
"""


def distancia(p, q):
    """Distancia euclídea entre p=(x1, y1) y q=(x2, y2).

    Pseudocódigo:
        DEVOLVER raiz((x2 - x1)^2 + (y2 - y1)^2)
    Pista: math.hypot
    """
    dx = q[0] - p[0]
    dy = q[1] - p[1]
    return (dx**2 + dy**2) ** 0.5


def orientacion(a, b, c):
    """Giro de a→b→c: >0 antihorario, <0 horario, 0 colineales.

    Pseudocódigo (producto vectorial en 2D):
        DEVOLVER (b.x - a.x)*(c.y - a.y) - (b.y - a.y)*(c.x - a.x)
    """
    return (b[0] - a[0])*(c[1] - a[1]) - (b[1] - a[1])*(c[0] - a[0])


def se_cortan(p1, p2, q1, q2):
    """True si el segmento p1-p2 corta al segmento q1-q2.

    Idea del PDF (5.5): cada segmento «cubre» la línea del otro, es decir,
    sus extremos quedan a lados distintos.
        d1 := orientacion(q1, q2, p1) ; d2 := orientacion(q1, q2, p2)
        d3 := orientacion(p1, p2, q1) ; d4 := orientacion(p1, p2, q2)
        SI d1 y d2 tienen signo distinto Y d3 y d4 tienen signo distinto: DEVOLVER True
        (casos límite: si algún d = 0, comprobar si ese punto cae sobre el otro segmento)
        DEVOLVER False
    """
    d1 = orientacion(q1, q2, p1)
    d2 = orientacion(q1, q2, p2)
    d3 = orientacion(p1, p2, q1)
    d4 = orientacion(p1, p2, q2)
    return d1 * d2 < 0 and d3 * d4 < 0


def tramo_valido(p, q, poligonos):
    """True si el tramo p→q NO cruza ningún polígono no-fly.

    PARA cada poligono, PARA cada lado (v[i], v[i+1 mod n]):
        SI se_cortan(p, q, v[i], v[i+1]): DEVOLVER False
    DEVOLVER True
    (Mejora opcional: comprobar también que el punto medio no está DENTRO, apartado 5.7)
    """
    for poligono in poligonos:        # para cada zona prohibida...
        n = len(poligono)             # len = cuántas esquinas tiene
        for i in range(n):            # i = 0, 1, 2, ..., n-1
            a = poligono[i]           # esquina i
            b = poligono[(i + 1) % n] # esquina siguiente
            if se_cortan(p, q, a, b):
                return False
    return True
