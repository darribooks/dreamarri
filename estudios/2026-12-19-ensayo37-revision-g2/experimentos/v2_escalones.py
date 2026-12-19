"""Revisión · V2 · Superficie escalonada al girar la caja (estudios 34 y 35 de Codex).

Caja de 5 × 4 × 2,5 m girada alrededor del eje vertical, celdas de 10,75 cm. Una celda es aire si
su centro cae dentro de la caja. Se cuentan el volumen representado y las caras expuestas
aire–sólido, y se comprueba que ponderar cada cara por |n·e| (normal de la pared física por el
eje de la cara) recupera el área real. Dos colocaciones de la malla (centro o vértice de celda en
el centro de la caja) para ver cuánto pesa el redondeo.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import RES, GENELEC, HAMILTON, DESFASE_ANILLO

import json
from pathlib import Path
import numpy as np

OUT = RES
DIM = np.array([5.0, 4.0, 2.5])
H = 0.1075


def voxel(ang, desfase):
    c, s = np.cos(np.radians(ang)), np.sin(np.radians(ang))
    R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])            # caja → mundo
    ext = np.abs(R) @ DIM / 2 + 2 * H
    n = np.ceil(2 * ext / H).astype(int) + 2
    ax = [(np.arange(k) - k // 2 + desfase) * H for k in n]
    X, Y, Z = np.meshgrid(*ax, indexing='ij')
    P = np.stack([X, Y, Z], -1) @ R                              # mundo → caja
    aire = np.all(np.abs(P) <= DIM / 2, -1)
    vol = aire.sum() * H ** 3
    area = 0.0; area_proy = 0.0
    for e in range(3):
        a0 = np.take(aire, range(aire.shape[e] - 1), axis=e)
        a1 = np.take(aire, range(1, aire.shape[e]), axis=e)
        cara = a0 ^ a1
        area += cara.sum() * H ** 2
        # normal física de la pared más cercana en el punto medio de la cara
        Pm = (np.take(P, range(P.shape[e] - 1), axis=e) + np.take(P, range(1, P.shape[e]), axis=e)) / 2
        q = Pm[cara] / (DIM / 2)
        k = np.argmax(np.abs(q), -1)
        nloc = np.eye(3)[k] * np.sign(q[np.arange(len(q)), k])[:, None]
        nmun = nloc @ R.T
        area_proy += np.sum(np.abs(nmun[:, e])) * H ** 2
    return vol, area, area_proy


res = []
for desfase in (0.0, 0.5):
    for ang in (0, 15, 30, 45):
        v, a, ap = voxel(ang, desfase)
        res.append(dict(giro=ang, malla_desplazada_media_celda=bool(desfase), volumen_m3=round(v, 2), area_m2=round(a, 2),
                        area_ponderada_m2=round(ap, 2)))
        print(res[-1])
print('real: 50,00 m³ y 85,00 m²')
(OUT / 'v2_escalones.json').write_text(json.dumps(dict(celda_m=H, real=dict(volumen=50.0, area=85.0), casos=res), indent=1, ensure_ascii=False))
