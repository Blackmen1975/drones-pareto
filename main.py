"""Punto de entrada único:  python main.py instances/ejemplo_mini.json

Ejecuta los 3 enfoques sobre una instancia y muestra el frente de Pareto de cada uno.
"""
import sys
from common.modelo import cargar_instancia


def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <instancia.json>")
        return
    inst = cargar_instancia(sys.argv[1])
    print("Instancia:", inst.get("nombre"), "| destinos:", len(inst["destinos"]))
    # TODO: para alfa en [0, 0.25, 0.5, 0.75, 1]:
    #   llamar a exact_bb, geo_heuristic y metaheuristic -> evaluar_ruta -> frente_pareto
    #   imprimir los resultados de cada técnica


if __name__ == "__main__":
    main()
