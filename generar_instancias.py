"""Genera las 4 instancias del enunciado: N = 10, 15, 20 y 25 con 3 polígonos no-fly."""
import json
import random

ZONAS = [
    [[22, 58], [32, 58], [32, 68], [22, 68]],
    [[63, 62], [73, 62], [73, 72], [63, 72]],
    [[42, 15], [54, 15], [48, 25]],
]

def dentro_caja(x, y, zona):
    xs = [p[0] for p in zona]
    ys = [p[1] for p in zona]
    return min(xs) <= x <= max(xs) and min(ys) <= y <= max(ys)

for N in [10, 15, 20, 25]:
    rng = random.Random(N)        # semilla fija = mismos mapas cada vez (reproducible)
    destinos = []
    while len(destinos) < N:
        x = rng.randint(2, 98)
        y = rng.randint(2, 98)
        if any(dentro_caja(x, y, z) for z in ZONAS):
            continue              # no poner entregas dentro de una zona prohibida
        destinos.append({"id": len(destinos) + 1, "x": x, "y": y,
                         "riesgo": round(rng.random(), 2)})
    inst = {
        "nombre": f"N{N}",
        "hub": {"id": 0, "x": 50, "y": 45},
        "destinos": destinos,
        "estaciones_recarga": [{"id": 100, "x": 10, "y": 10}, {"id": 101, "x": 90, "y": 90}],
        "bateria_max": 200,
        "consumo_por_unidad": 1.0,
        "no_fly":   ZONAS,
    }
    with open(f"instances/N{N}.json", "w", encoding="utf-8") as f:
        json.dump(inst, f, indent=2)
    print("Creada", f"instances/N{N}.json")