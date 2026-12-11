# Planificación multiobjetivo de rutas de drones (DAA, Actividad 2)

> PLANTILLA: completa cada apartado con tu propio texto.

## Qué hace
TODO: dos líneas sobre el problema y los tres enfoques.

## Estructura
- `common/`: geometría (intersección de segmentos), modelo de evaluación y Pareto.
- `exact_bb/`: Branch and Bound con poda por cotas.
- `geo_heuristic/`: heurística de visibilidad.
- `metaheuristic/`: simulated annealing.
- `instances/`: instancias .json (dataset).
- `results/`: CSV y gráficas.

## Cómo ejecutar
```
pip install -r requirements.txt
python main.py instances/N10.json        # o:  make run
python generar_instancias.py && python experimentos.py
```

## Formato de instancia
TODO: explica los campos (mira instances/ejemplo_mini.json).
