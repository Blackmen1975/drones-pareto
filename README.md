# drones-pareto

Planificación multiobjetivo de rutas de drones en entornos urbanos (Actividad 2, Diseño Avanzado de Algoritmos).

Un dron sale de un hub, visita una vez cada destino y vuelve (circuito hamiltoniano). Se minimizan tres objetivos: **distancia**, **riesgo** y **número de recargas**, sin cruzar zonas prohibidas (polígonos no-fly).

## Requisitos
- Python 3.10 o superior (probado con 3.14.3)
- `pip install -r requirements.txt` (solo matplotlib)

## Ejecución (un solo comando)
```
python main.py instances/N10.json
```
Muestra el frente de Pareto (distancia, riesgo, recargas) de las tres técnicas. Sirve cualquiera de las instancias: `N10`, `N15`, `N20` o `N25`.

Experimentos completos (5 réplicas, tiempo de CPU, memoria pico y gráficas en `results/`, aprox. 7 minutos):
```
python experimentos.py
```
Para volver a crear las instancias: `python generar_instancias.py`

## Estructura
| Carpeta / archivo | Contenido |
|---|---|
| `common/geometria.py` | distancia, orientación, cruce de segmentos y comprobación de zonas no-fly |
| `common/modelo.py` | lectura de instancias y evaluación de una ruta (distancia, riesgo, recargas) |
| `common/pareto.py` | dominancia, frente de Pareto, hipervolumen 2D y diversidad |
| `exact_bb/` | Branch and Bound con cota optimista y límite de tiempo |
| `geo_heuristic/` | vecino más cercano con visibilidad (geométrico) |
| `metaheuristic/` | recocido simulado con movimiento 2-opt |
| `instances/` | mapas N10, N15, N20 y N25 (3 polígonos no-fly, semilla fija) |
| `results/` | `resultados.csv` y las gráficas `tiempo_vs_N.png`, `hipervolumen.png` y `diversidad.png` |

## Dataset
Generado con `generar_instancias.py`: destinos aleatorios en un mapa de 100 × 100 con `random.Random(N)` (reproducible), riesgo entre 0 y 1, hub en (50, 45), estaciones de recarga en (10, 10) y (90, 90), batería 200 y consumo 1 por unidad de distancia.
