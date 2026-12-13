"""Experimentos: 5 réplicas por técnica e instancia, tiempo de CPU, memoria pico y 3 gráficas."""
import csv
import time
import tracemalloc

import matplotlib
matplotlib.use("Agg")                 # dibuja en archivo, sin abrir ventanas
import matplotlib.pyplot as plt

from common.modelo import cargar_instancia, evaluar_ruta
from common.pareto import frente_pareto, hipervolumen_2d, diversidad
from exact_bb.ramificacion_poda import resolver as bb
from geo_heuristic.visibilidad import resolver as geo
from metaheuristic.recocido import resolver as sa

TAMANOS = [10, 15, 20, 25]
ALFAS = [0, 0.25, 0.5, 0.75, 1]       # cada alfa da una ruta = un punto candidato del frente
REPLICAS = 5
LIMITE_BB = 2                         # segundos de CPU por cada alfa en el B&B
TECNICAS = ["B&B", "Geometrica", "Recocido"]


def ejecutar(tecnica, inst, semilla):
    """Devuelve las rutas de una técnica para todos los alfas."""
    rutas = []
    for a in ALFAS:
        if tecnica == "B&B":
            ruta, _ = bb(inst, a, limite_segundos=LIMITE_BB)
        elif tecnica == "Geometrica":
            ruta = geo(inst, a)
        else:
            ruta = sa(inst, a, semilla=semilla)
        rutas.append(ruta)
    return rutas


filas = []                            # una fila por (N, técnica, réplica)
for N in TAMANOS:
    inst = cargar_instancia(f"instances/N{N}.json")
    for tec in TECNICAS:
        for rep in range(REPLICAS):
            t0 = time.process_time()
            rutas = ejecutar(tec, inst, semilla=rep)
            t = time.process_time() - t0
            if rep == 0:                      # memoria: una medición aparte (tracemalloc ralentiza mucho)
                tracemalloc.start()
                ejecutar(tec, inst, semilla=rep)
                pico = tracemalloc.get_traced_memory()[1] / 1024          # KB
                tracemalloc.stop()
            puntos = []
            for r in rutas:
                ev = evaluar_ruta(inst, r)
                if ev is not None:
                    puntos.append((ev[0], ev[1]))                   # (distancia, riesgo)
            frente = frente_pareto(list(set(puntos)))           # quita repetidos y dominados
            filas.append({"N": N, "tecnica": tec, "replica": rep, "tiempo_s": t,
                          "memoria_kb": pico, "frente": frente})
            print(N, tec, rep, round(t, 3), "s", len(frente), "puntos en el frente")

# Punto de referencia del hipervolumen: el mismo para las 3 técnicas de cada N
for N in TAMANOS:
    todos = [p for f in filas if f["N"] == N for p in f["frente"]]
    ref = (max(p[0] for p in todos) * 1.1, max(p[1] for p in todos) * 1.1)
    for f in filas:
        if f["N"] == N:
            f["hipervolumen"] = hipervolumen_2d(f["frente"], ref)
            f["diversidad"] = diversidad(f["frente"])

with open("results/resultados.csv", "w", newline="", encoding="utf-8") as fh:
    campos = ["N", "tecnica", "replica", "tiempo_s", "memoria_kb", "hipervolumen", "diversidad", "frente"]
    w = csv.DictWriter(fh, fieldnames=campos)
    w.writeheader()
    for f in filas:
        w.writerow(f)


def media(N, tec, campo):
    valores = [f[campo] for f in filas if f["N"] == N and f["tecnica"] == tec]
    return sum(valores) / len(valores)


print("\nN  técnica      tiempo(s)  memoria(KB)  hipervolumen  diversidad")
for N in TAMANOS:
    for tec in TECNICAS:
        print(N, tec.ljust(11), round(media(N, tec, "tiempo_s"), 3), round(media(N, tec, "memoria_kb"), 1),
              round(media(N, tec, "hipervolumen"), 1), round(media(N, tec, "diversidad"), 1))

for campo, archivo, titulo, log in [("tiempo_s", "tiempo_vs_N.png", "Tiempo medio de CPU (s)", True),
                                     ("hipervolumen", "hipervolumen.png", "Hipervolumen medio", False),
                                     ("diversidad", "diversidad.png", "Diversidad media", False)]:
    plt.figure()
    for tec in TECNICAS:
        plt.plot(TAMANOS, [max(media(N, tec, campo), 0.001) for N in TAMANOS], marker="o", label=tec)
    if log:
        plt.yscale("log")
    plt.xlabel("N (destinos)")
    plt.ylabel(titulo)
    plt.title(titulo + " frente a N")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig("results/" + archivo, dpi=150)
    plt.close()
print("Gráficas guardadas en results/")