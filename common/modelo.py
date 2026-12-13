"""Lectura de instancias .json y evaluación de una ruta (Modelado formal de la memoria)."""
import json
from common.geometria import distancia, tramo_valido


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
    pos = {d["id"]: (d["x"], d["y"]) for d in inst["destinos"]}
    riesgo = {d["id"]: d["riesgo"] for d in inst["destinos"]}
    hub = (inst["hub"]["x"], inst["hub"]["y"])
    estaciones = [(e["x"], e["y"]) for e in inst["estaciones_recarga"]]
    puntos = [hub] + [pos[i] for i in ruta] + [hub]
    riesgos = [0] + [riesgo[i] for i in ruta] + [0]

    dist_total = 0
    riesgo_total = 0
    recargas = 0
    bateria = inst["bateria_max"]
    consumo = inst["consumo_por_unidad"]

    for k in range(len(puntos) - 1):
        a = puntos[k]
        b = puntos[k + 1]
        if not tramo_valido(a, b, inst["no_fly"]):
            return None
        d = distancia(a, b)
        if d * consumo > bateria:
            e = min(estaciones, key=lambda s: distancia(a, s))
            d = distancia(a, e) + distancia(e, b)
            recargas = recargas + 1
            bateria = inst["bateria_max"] - distancia(e, b) * consumo
        else:
            bateria = bateria - d * consumo
        dist_total = dist_total + d
        riesgo_total = riesgo_total + d * (riesgos[k] + riesgos[k + 1]) / 2
    return (dist_total, riesgo_total, recargas)
