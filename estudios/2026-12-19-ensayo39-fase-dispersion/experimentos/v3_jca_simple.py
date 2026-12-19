"""Ensayo 39 · V3 · ¿Mejora la fase del JCA simple con otras relaciones entre σ y las longitudes?

El JCA simple de la biblioteca deduce Λ = √(8·α∞·η/(σ·φ))/c y Λ' = r·Λ con c = 1, r = 2, φ = 0,95.
Se buscan (c, r, φ) en una rejilla con validación cruzada entre familias: se elige con la melamina y
se evalúa en la lana de vidrio, y al revés. Solo se cambia el valor por defecto si mejora en las dos
direcciones. Mismos datos y métrica que V1 (error angular medio de R, σ de cada probeta).
"""
import json, os, sys, itertools
from pathlib import Path
import numpy as np

AQUI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(os.environ.get('BIBLIOTECA', AQUI.parent / '2026-12-19-ensayo38-materiales-impedancia'))))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from materiales import modelos as M  # noqa: E402
import v1_fase_tubo as V1  # noqa: E402  (carga los datos y la métrica)

A = V1.AIRE


def error(pid, c, r, phi):
    p = V1.paneles[pid]
    Rx = np.array([complex(a, b) for a, b in V1.tubos[pid]])
    L = np.sqrt(8 * A['eta'] / (p['sigma'] * phi)) / c
    capa = dict(tipo='poroso_jca', espesor=p['depth'], sigma=p['sigma'], phi=phi, alfa_inf=1.0, Lambda=L, Lambda_p=r * L)
    return V1.metricas(V1.R_de([capa]), Rx)['fase_grados']


fam = {'melamina': ['melamine1', 'melamine2', 'melamine3'], 'lana': ['glasswool1', 'glasswool2']}
rejilla = list(itertools.product([0.6, 0.8, 1.0, 1.2, 1.4, 1.7, 2.0], [1.5, 2.0, 2.5, 3.0], [0.95, 0.98, 0.99]))
tabla = {g: {k: float(np.mean([error(p, *k) for p in fam[g]])) for k in rejilla} for g in fam}
actual = (1.0, 2.0, 0.95)
salida = dict(actual={g: round(tabla[g][actual], 2) for g in fam})
for elige, prueba in (('melamina', 'lana'), ('lana', 'melamina')):
    k = min(rejilla, key=lambda q: tabla[elige][q])
    salida[f'elegido_con_{elige}'] = {'c': k[0], 'r': k[1], 'phi': k[2], 'error_en_su_familia': round(tabla[elige][k], 2),
                                      f'error_en_{prueba}': round(tabla[prueba][k], 2),
                                      f'error_actual_en_{prueba}': round(tabla[prueba][actual], 2)}
comun = min(rejilla, key=lambda q: tabla['melamina'][q] + tabla['lana'][q])
salida['mejor_conjunto'] = dict(c=comun[0], r=comun[1], phi=comun[2], **{g: round(tabla[g][comun], 2) for g in fam})
print(json.dumps(salida, indent=1, ensure_ascii=False))
(V1.RES / 'v3_jca_simple.json').write_text(json.dumps(salida, indent=1, ensure_ascii=False))
