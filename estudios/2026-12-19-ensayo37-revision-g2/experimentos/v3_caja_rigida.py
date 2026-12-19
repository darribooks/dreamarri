"""Revisión · V3 · Caja rígida: 7 frente a 25 puntos contra la serie modal (estudios 35 y 36).

Implementación propia en NumPy: malla centrada en celdas de 12,5 cm (40 × 32 × 20 en 5 × 4 × 2,5 m),
paredes rígidas por extensión par (equivale a quitar los enlaces que cruzan la pared), salto de
rana con λ² = 1/3, presión inicial limitada en banda (suma de modos con rampa coseno) y velocidad
inicial nula. La referencia es la serie modal continua en los mismos puntos. Se mide, en los
primeros 80 ms con media ventana coseno en los últimos 12 ms y cada 2 Hz:
  · error de nivel y de fase circular donde la referencia está a menos de 35 dB de su máximo;
  · valles (mínimo local ≥ 3 dB por debajo de los dos flancos a ±6 Hz) emparejados a ±2 Hz.
Fuente y receptores propios (los de Codex no figuran en el informe): los resultados se comparan en
orden de magnitud, no cifra a cifra.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import RES, GENELEC, HAMILTON, DESFASE_ANILLO

import json
from pathlib import Path
import numpy as np

OUT = RES
C = 343.0
L = np.array([5.0, 4.0, 2.5])
H = 0.125
N = np.round(L / H).astype(int)
DT = H / (C * np.sqrt(3))
T_FIN = 0.080
FUENTE = (6, 9, 4)
RECEP = [(30, 22, 15), (17, 5, 11), (35, 27, 2)]


def modos(fmax):
    ii, jj, kk = [np.arange(int(np.ceil(fmax * 2 * L[d] / C)) + 1) for d in range(3)]
    I, J, K = np.meshgrid(ii, jj, kk, indexing='ij')
    f = C / 2 * np.sqrt((I / L[0]) ** 2 + (J / L[1]) ** 2 + (K / L[2]) ** 2)
    sel = (f > 0) & (f <= fmax)
    return I[sel], J[sel], K[sel], f[sel]


def phi(i, j, k, celda):
    x = [(celda[d] + 0.5) * H for d in range(3)]
    return np.cos(np.pi * i * x[0] / L[0]) * np.cos(np.pi * j * x[1] / L[1]) * np.cos(np.pi * k * x[2] / L[2])


def norma(i, j, k):
    return np.prod([np.where(m == 0, N[d], N[d] / 2) for d, m in enumerate((i, j, k))], 0)


def S_eje(u, e):
    g = np.concatenate([np.take(u, [0], axis=e), u, np.take(u, [-1], axis=e)], axis=e)
    return -(np.take(g, range(2, g.shape[e]), axis=e) - 2 * u + np.take(g, range(0, g.shape[e] - 2), axis=e))


def operador(u, orden):
    Si = [S_eje(u, e) for e in range(3)]
    S = Si[0] + Si[1] + Si[2]
    if orden == 2:
        return S
    SS = S_eje(S, 0) + S_eje(S, 1) + S_eje(S, 2)
    return S + (S_eje(Si[0], 0) + S_eje(Si[1], 1) + S_eje(Si[2], 2) - SS / 3) / 12


def simular(fa, fb, orden):
    I, J, K, f = modos(fb)
    w = np.where(f <= fa, 1.0, 0.5 * (1 + np.cos(np.pi * (f - fa) / (fb - fa))))
    coef = w * phi(I, J, K, FUENTE) / norma(I, J, K)
    X = [(np.arange(N[d]) + 0.5) * H for d in range(3)]
    cx = np.cos(np.pi * I[:, None] * X[0][None] / L[0])
    cy = np.cos(np.pi * J[:, None] * X[1][None] / L[1])
    cz = np.cos(np.pi * K[:, None] * X[2][None] / L[2])
    u0 = np.einsum('m,mi,mj,mk->ijk', coef, cx, cy, cz)
    pasos = int(T_FIN / DT)
    t = np.arange(pasos) * DT
    rec = np.zeros((len(RECEP), pasos))
    um, u = None, u0
    for n in range(pasos):
        for r, (a, b, c) in enumerate(RECEP):
            rec[r, n] = u[a, b, c]
        Lu = operador(u, orden)
        if um is None:
            un = u - Lu / 6                      # primer paso con velocidad inicial nula
        else:
            un = 2 * u - um - Lu / 3
        um, u = u, un
    ref = np.stack([np.sum(coef[:, None] * phi(I, J, K, rc)[:, None] * np.cos(2 * np.pi * f[:, None] * t[None]), 0) for rc in RECEP])
    return t, rec, ref


def espectro(t, x, fr):
    w = np.ones_like(t); m = t > T_FIN - 0.012
    w[m] = np.cos(0.5 * np.pi * (t[m] - (T_FIN - 0.012)) / 0.012)
    return (x * w) @ np.exp(-2j * np.pi * np.outer(t, fr)) * DT


def valles(db, fr):
    out = []
    paso = fr[1] - fr[0]; k = int(round(6 / paso))
    for i in range(k, len(fr) - k):
        if db[i] == db[i - 1:i + 2].min() and db[i] <= db[i - k] - 3 and db[i] <= db[i + k] - 3:
            out.append(fr[i])
    return np.array(out)


def comparar(banda, orden, t, rec, ref):
    fr = np.arange(banda[0], banda[1] + 1, 2.0)
    lv, ph, acierto, total, falsos = [], [], 0, 0, 0
    for r in range(len(RECEP)):
        X, R = espectro(t, rec[r], fr), espectro(t, ref[r], fr)
        dX, dR = 20 * np.log10(abs(X)), 20 * np.log10(abs(R))
        ok = dR > dR.max() - 35
        lv += list(abs(dX - dR)[ok]); ph += list(abs(np.angle(X * np.conj(R), deg=True))[ok])
        vR, vX = valles(dR, fr), valles(dX, fr)
        usados = set()
        for v in vR:
            c = [j for j, x in enumerate(vX) if abs(x - v) <= 2 and j not in usados]
            if c:
                usados.add(c[0]); acierto += 1
        total += len(vR); falsos += len(vX) - len(usados)
    return dict(error_nivel_db=round(float(np.mean(lv)), 3), error_fase_grados=round(float(np.mean(ph)), 2),
                valles=f'{acierto}/{total}', falsos=falsos)


res = []
for banda, fa, fb in [((80, 290), 325, 440), ((160, 580), 610, 800)]:
    for orden in (2, 4):
        t, rec, ref = simular(fa, fb, orden)
        r = dict(banda_hz=banda, puntos=7 if orden == 2 else 25, **comparar(banda, orden, t, rec, ref))
        res.append(r); print(r)
(OUT / 'v3_caja_rigida.json').write_text(json.dumps(dict(celda_m=H, fuente=FUENTE, receptores=RECEP, casos=res), indent=1, ensure_ascii=False))
