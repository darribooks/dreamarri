"""Revisión · V6 · Directividad desde dos cortes polares frente a una malla de 10° (estudio 37).

8030C, lado medido. Direcciones de control: las 324 con acimut y elevación impares en la rejilla de
5° (centros de las celdas de la malla de 10°), que no entran en ninguna reconstrucción. Cinco bandas
de octava (500 Hz – 8 kHz), nivel por energía media en la banda. Reconstrucciones, en dB:
  · dos cortes cada 10° (horizontal y vertical, arriba y abajo por separado) combinados con el
    ángulo fuera del eje α y el giro ψ alrededor del eje: L = cos²ψ·L_H(α) + sen²ψ·L_V(α);
  · malla de 10°: interpolación bilineal en acimut y elevación con los cuatro vecinos.
Error medio absoluto ponderado por cos(elev), las cinco bandas por igual. La rutina de dos cortes
del motor de Codex (measuredRadiation) no está en las carpetas; esta es una combinación estándar
propia, así que la cifra de dos cortes puede diferir de la suya.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import RES, GENELEC, HAMILTON, DESFASE_ANILLO

import json
from pathlib import Path
import numpy as np

OUT = RES
FS = 44100
raw = np.load(GENELEC, mmap_mode='r')
dat = raw[:37, :, :2048].astype(float)
dat[:, :, 1536:] *= np.cos(np.linspace(0, np.pi / 2, 512)) ** 2
P = abs(np.fft.rfft(dat, axis=-1)) ** 2
f = np.fft.rfftfreq(2048, 1 / FS)
BANDAS = [500, 1000, 2000, 4000, 8000]
Lb = np.stack([10 * np.log10(P[..., (f >= b / np.sqrt(2)) & (f < b * np.sqrt(2))].mean(-1)) for b in BANDAS], -1)
Lb -= Lb[0, 18]                                   # relativo al eje
ia, ie = np.indices((37, 37))
az, el = np.radians(5 * ia), np.radians(5 * ie - 90)
x, y, z = np.cos(az) * np.cos(el), np.sin(el), np.sin(az) * np.cos(el)
ctrl = (ia % 2 == 1) & (ie % 2 == 1)
print('direcciones de control', ctrl.sum())

# cortes cada 10° en función del ángulo fuera del eje α (0–180°)
alf = np.arange(0, 181, 10)
corte_h = np.stack([Lb[a // 5, 18] for a in alf])                          # el = 0, az = α
def vertical(signo):
    filas = []
    for a in alf:
        if a <= 90:
            filas.append(Lb[0, 18 + signo * a // 5])                       # az = 0, el = ±α
        else:
            filas.append(Lb[36, 18 + signo * (180 - a) // 5])              # az = 180, el = ±(180−α)
    return np.stack(filas)
corte_arriba, corte_abajo = vertical(+1), vertical(-1)

def interp(c, a):
    return np.stack([np.interp(a, alf, c[:, k]) for k in range(c.shape[1])], -1)

alfa = np.degrees(np.arccos(np.clip(x, -1, 1)))
r = np.hypot(y, z) + 1e-12
c2, s2 = (z / r) ** 2, (y / r) ** 2
L_dos = np.empty_like(Lb)
for i, j in zip(*np.nonzero(ctrl)):
    v = corte_arriba if y[i, j] >= 0 else corte_abajo
    L_dos[i, j] = c2[i, j] * interp(corte_h, alfa[i, j]) + s2[i, j] * interp(v, alfa[i, j])
L_malla = np.empty_like(Lb)
for i, j in zip(*np.nonzero(ctrl)):
    L_malla[i, j] = 0.25 * (Lb[i - 1, j - 1] + Lb[i + 1, j - 1] + Lb[i - 1, j + 1] + Lb[i + 1, j + 1])

w = np.cos(el[ctrl])
def err(L):
    e = abs(L[ctrl] - Lb[ctrl])
    porb = (w[:, None] * e).sum(0) / w.sum()
    return dict(medio_db=round(float(porb.mean()), 3), por_banda_db=dict(zip(map(str, BANDAS), np.round(porb, 3).tolist())))
res = dict(comparaciones=int(ctrl.sum() * len(BANDAS)), dos_cortes=err(L_dos), malla_10=err(L_malla))
print(res)
(OUT / 'v6_dos_cortes.json').write_text(json.dumps(res, indent=1, ensure_ascii=False))
