"""Revisión · V5 · Modelo complejo de orden 2 del Genelec 8030C en direcciones reservadas (estudio 40).

Datos: 8030C.npy (Jade Hochschule, CC BY 4.0), 44,1 kHz, respuestas de 2048 muestras con rampa
coseno² en las últimas 512, normalizadas al eje (acimut 0°, elevación 0°). Lado medido (acimut
0–180°). Mismo reparto que el estudio 40: se ajusta con las direcciones de rejilla de 10° (323) y se
evalúa en las otras 972 (polos fuera). Pesos cos(elev), mitad en los planos de simetría.
Base de orden 2 que vale 1 en el eje: [x−1, y, x²−z²−1, y²−z², 2xy]; mínimos cuadrados complejos
por frecuencia. Errores ponderados de nivel (dB) y fase (°) a las frecuencias del estudio (≤ 500 Hz).

Implementación propia: no pasa por el proyector del motor de Codex, así que mide solo lo que el
modelo de 5 coeficientes puede representar. Comparaciones:
  · omni (1 en todas direcciones);
  · solo módulo medido con fase cero (lo mejor que puede hacer un modelo sin fase);
  · orden 2 complejo;
  · orden 2 complejo tras quitar el desfase de reloj por anillo del ensayo 34 (estimado con la
    llegada de banda ancha, no con estas frecuencias);
  · orden 3 completo (armónicos esféricos simétricos izquierda-derecha), para ver si sobra orden.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import RES, GENELEC, HAMILTON, DESFASE_ANILLO

import json, sys
from pathlib import Path
import numpy as np

OUT = RES
FS = 44100
HZ = np.array([200, 215, 250, 275, 315, 355, 400, 445, 500])

raw = np.load(GENELEC, mmap_mode='r')
assert raw.shape == (72, 37, 10000) and np.array_equal(raw[1:36], raw[:36:-1])
dat = raw[:37, :, :2048].astype(float)
dat[:, :, 1536:] *= np.cos(np.linspace(0, np.pi / 2, 512)) ** 2
ia, ie = np.indices(dat.shape[:2])
az, el = np.radians(5 * ia), np.radians(5 * ie - 90)
x, y, z = np.cos(az) * np.cos(el), np.sin(el), np.sin(az) * np.cos(el)
peso = np.cos(el) * np.where((ia == 0) | (ia == 36), 0.5, 1)
ent = (ia % 2 == 0) & (ie % 2 == 0) & (ie > 0) & (ie < 36)
res_ = (~ent) & (ie > 0) & (ie < 36)
print('entrenamiento', ent.sum(), 'reserva', res_.sum())

nucleo = np.exp(-2j * np.pi / FS * np.outer(np.arange(2048), HZ))
H0 = dat @ nucleo
d_anillo = np.load(DESFASE_ANILLO)      # s, por elevación
H1 = H0 * np.exp(2j * np.pi * HZ[None, None, :] * d_anillo[None, :, None])
H0 = H0 / H0[0, 18]; H1 = H1 / H1[0, 18]


def base(orden):
    if orden == 2:
        return np.stack([x - 1, y, x * x - z * z - 1, y * y - z * z, 2 * x * y], -1)
    # orden 3 simétrico en z (izquierda-derecha): monomios xᵃ yᵇ z²ᶜ con grado ≤ 3, menos 1
    cols = []
    for a in range(4):
        for b in range(4 - a):
            for c in range(0, 4 - a - b, 2):
                if a + b + c == 0:
                    continue
                m = x ** a * y ** b * z ** c
                cols.append(m - 1.0 ** a * 0 ** b * 0 ** c)       # vale 0 en el eje (x=1, y=z=0)
    return np.stack(cols, -1)


def errores(Hm, H):
    w = peso[res_]
    lv = abs(20 * np.log10(np.maximum(abs(Hm[res_]), 1e-6) / abs(H[res_])))
    ph = abs(np.angle(Hm[res_] * np.conj(H[res_]), deg=True))
    return dict(nivel_db=round(float((w[:, None] * lv).sum() / w.sum() / len(HZ)), 3),
                fase_grados=round(float((w[:, None] * ph).sum() / w.sum() / len(HZ)), 2),
                fase_por_frecuencia=[round(float((w * ph[:, k]).sum() / w.sum()), 2) for k in range(len(HZ))])


def ajuste(H, orden):
    A = base(orden)
    sw = np.sqrt(peso[ent])
    p = np.linalg.lstsq(A[ent] * sw[:, None], (H[ent] - 1) * sw[:, None], rcond=None)[0]
    return 1 + A @ p, A.shape[-1]


out = dict(frecuencias=HZ.tolist(), entrenamiento=int(ent.sum()), reserva=int(res_.sum()))
out['omni'] = errores(np.ones_like(H0), H0)
out['solo_modulo_medido'] = errores(abs(H0) + 0j, H0)
Hm, n = ajuste(H0, 2); out['orden2_complejo'] = errores(Hm, H0); out['orden2_complejo']['coeficientes'] = n
Hm, n = ajuste(H1, 2); out['orden2_complejo_reloj_corregido'] = errores(Hm, H1)
Hm, n = ajuste(H0, 3); out['orden3_complejo'] = errores(Hm, H0); out['orden3_complejo']['coeficientes'] = n
Hm, n = ajuste(H1, 3); out['orden3_complejo_reloj_corregido'] = errores(Hm, H1)
for k, v in out.items():
    if isinstance(v, dict):
        print(k, v.get('nivel_db'), v.get('fase_grados'), v.get('coeficientes', ''))
(OUT / 'v5_8030c_reserva.json').write_text(json.dumps(out, indent=1, ensure_ascii=False))
