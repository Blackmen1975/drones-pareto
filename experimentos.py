"""Experimentos: 5 réplicas por algoritmo e instancia, tiempo medio y memoria pico, más las 3 gráficas.

Herramientas: time.process_time(), tracemalloc (pico de memoria) y matplotlib (plt.yscale("log")).
Pseudocódigo:
    PARA cada instancia, PARA cada algoritmo, REPETIR 5 veces (semilla distinta):
        tracemalloc.start() ; t0 := process_time() ; ejecutar ; t := process_time() - t0
        pico := tracemalloc.get_traced_memory()[1] ; tracemalloc.stop()
    guardar en results/resultados.csv
    Gráfica 1: tiempo medio frente a N (escala log)  -> results/tiempo_vs_N.png
    Gráfica 2: hipervolumen por técnica              -> results/hipervolumen.png
    Gráfica 3: diversidad por técnica                -> results/diversidad.png
"""
raise SystemExit("TODO: escribe los experimentos")
