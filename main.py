"""Punto de entrada único:  python main.py instances/N10.json

Ejecuta los 3 enfoques sobre una instancia y muestra el frente de Pareto de cada uno.
"""
import sys

from common.modelo import cargar_instancia, evaluar_ruta
from common.pareto import frente_pareto
from exact_bb.ramificacion_poda import resolver as bb
from geo_heuristic.visibilidad import resolver as geo
from metaheuristic.recocido import resolver as sa

ALFAS = [0, 0.25, 0.5, 0.75, 1]


def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <instancia.json>")
        return
    inst = cargar_instancia(sys.argv[1])
    print("Instancia:", inst.get("nombre"), "| destinos:", len(inst["destinos"]))
    tecnicas = {
        "B&B": lambda a: bb(inst, a, limite_segundos=2)[0],
        "Geometrica": lambda a: geo(inst, a),
        "Recocido": lambda a: sa(inst, a, semilla=0),
    }
    for nombre, resolver in tecnicas.items():
        puntos = []
        for a in ALFAS:
            ev = evaluar_ruta(inst, resolver(a))
            if ev is not None:
                puntos.append(ev)
        frente = frente_pareto(list(set(puntos)))
        print("\n" + nombre + ": frente de Pareto (distancia, riesgo, recargas)")
        for d, r, rec in sorted(frente):
            print(f"   {d:8.1f} {r:8.1f} {rec:3d}")


if __name__ == "__main__":
    main()