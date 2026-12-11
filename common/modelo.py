"""Lectura de instancias .json y evaluación de una ruta (Modelado formal de la memoria)."""
import json


def cargar_instancia(ruta_json):
    """Lee el .json y devuelve un diccionario. (Esta ya está hecha: es solo fontanería.)"""
    with open(ruta_json, encoding="utf-8") as f:
        return json.load(f)


def evaluar_ruta(inst, ruta):
    """Devuelve (distancia_total, riesgo_total, n_recargas) o None si la ruta no es válida.

    ruta = lista de ids de destinos en orden, SIN el hub (el hub va al principio y al final).

    Pseudocódigo:
        puntos := [hub] + destinos según ruta + [hub]
        dist := 0 ; riesgo := 0 ; bateria := bateria_max ; recargas := 0
        PARA cada tramo (a, b) consecutivo:
            SI NO tramo_valido(a, b, no_fly): DEVOLVER None
            d := distancia(a, b)
            SI d * consumo > bateria:           # no llega -> pasar por una estación
                (decide TÚ la regla: p. ej. desviarse a la estación válida más cercana,
                 recargas += 1, bateria := bateria_max, y sumar ese desvío a dist)
            dist += d ; bateria -= d * consumo ; riesgo += riesgo de b
        DEVOLVER (dist, riesgo, recargas)
    Esta regla de recarga es una DECISIÓN DE DISEÑO: explícala en la memoria.
    """
    raise NotImplementedError
