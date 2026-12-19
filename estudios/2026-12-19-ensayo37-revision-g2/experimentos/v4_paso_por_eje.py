"""Revisión · V4 · Redondear la sala a celdas enteras frente a paso distinto por eje (estudio 41).

Cuatro cajas rígidas con medidas que no caen en múltiplos de 12,5 cm. Dos mallas con el mismo número
de celdas por eje, N = round(L/0,125):
  · redondeada: celdas cúbicas de 12,5 cm; la caja queda en N·0,125 m;
  · por eje: paso hᵢ = Lᵢ/Nᵢ en cada eje; la caja conserva sus medidas.
Operador de 25 puntos generalizado a pasos distintos (misma idea de cuarto orden en el tiempo):
  L̂ = Σ aᵢdᵢ + (Σ aᵢdᵢ² − (Σ aᵢdᵢ)²)/12,  aᵢ = (cΔt/hᵢ)²,
con Δt escogido para que el máximo del símbolo en toda la zona de Brillouin sea 4 (límite estable).
Misma presión inicial física en las dos (suma de modos de la caja real, 80–290 Hz con rampa hasta
440 Hz). Referencia: serie modal de la caja real en las posiciones físicas de fuente y oyentes.
Los oyentes se comparan en el centro de su celda (aísla el efecto de las medidas) y, aparte, en su
posición real sin interpolar (añade el error de hasta media celda). Se mide el error de nivel y de fase en cada oyente y el error de la diferencia de fase entre
asientos (oyente 2 frente a oyente 1), donde la referencia está a menos de 35 dB de su máximo.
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
H0 = 0.125
T_FIN = 0.080
CAJAS = [(5.03, 4.02, 2.51), (4.37, 3.61, 2.77), (6.21, 4.83, 3.05), (3.94, 2.89, 2.43)]
FRAC_F = (0.17, 0.23, 0.31)                       # fuente, en fracción de cada medida
FRAC_R = [(0.74, 0.69, 0.42), (0.43, 0.15, 0.47), (0.88, 0.84, 0.12)]
FA, FB, BANDA = 325.0, 440.0, (80, 290)


def S_eje(u, e):
    g = np.concatenate([np.take(u, [0], axis=e), u, np.take(u, [-1], axis=e)], axis=e)
    return -(np.take(g, range(2, g.shape[e]), axis=e) - 2 * u + np.take(g, range(0, g.shape[e] - 2), axis=e))


def simbolo(a):
    g = np.linspace(0, 4, 41)
    D = np.stack(np.meshgrid(g, g, g, indexing='ij'))
    Sa = np.tensordot(a, D, 1)
    return Sa + (np.tensordot(a, D ** 2, 1) - Sa ** 2) / 12


def escala_estable(b):
    """Mayor s con 0 ≤ L̂(s·b) ≤ 4 en toda la zona (bisección; el símbolo no es homogéneo en s)."""
    lo, hi = 0.0, 3.0
    for _ in range(60):
        m = (lo + hi) / 2
        L = simbolo(m * b)
        lo, hi = (m, hi) if (L.max() <= 4 + 1e-12 and L.min() >= -1e-12) else (lo, m)
    return lo


def modos(L, fmax):
    ii, jj, kk = [np.arange(int(np.ceil(fmax * 2 * L[d] / C)) + 1) for d in range(3)]
    I, J, K = np.meshgrid(ii, jj, kk, indexing='ij')
    f = C / 2 * np.sqrt((I / L[0]) ** 2 + (J / L[1]) ** 2 + (K / L[2]) ** 2)
    s = (f > 0) & (f <= fmax)
    return I[s], J[s], K[s], f[s]


def phi(L, I, J, K, x):
    return np.cos(np.pi * I * x[0] / L[0]) * np.cos(np.pi * J * x[1] / L[1]) * np.cos(np.pi * K * x[2] / L[2])


def campo_real(L, I, J, K, coef, ejes):
    """Suma modal de la caja real evaluada en la malla (ejes = coordenadas físicas por eje)."""
    cs = [np.cos(np.pi * M[:, None] * x[None] / L[d]) for d, (M, x) in enumerate(zip((I, J, K), ejes))]
    return np.einsum('m,mi,mj,mk->ijk', coef, *cs)


def simular(L, N, h, xs, xr):
    I, J, K, f = modos(L, FB)
    w = np.where(f <= FA, 1.0, 0.5 * (1 + np.cos(np.pi * (f - FA) / (FB - FA))))
    vol = np.prod(L)
    nrm = np.prod([np.where(M == 0, 1.0, 0.5) for M in (I, J, K)], 0) * vol
    coef = w * phi(L, I, J, K, xs) / nrm
    ejes = [(np.arange(N[d]) + 0.5) * h[d] for d in range(3)]
    u = campo_real(L, I, J, K, coef, ejes)
    b = 1 / np.asarray(h) ** 2
    b = b / b.sum()
    a = escala_estable(b) * b                       # aᵢ = (cΔt/hᵢ)²
    dt = np.sqrt(a[0]) * h[0] / C
    idx = [tuple(int(np.clip(np.floor(r[d] / h[d]), 0, N[d] - 1)) for d in range(3)) for r in xr]
    pasos = int(T_FIN / dt)
    rec = np.zeros((len(xr), pasos)); um = None
    for n in range(pasos):
        for j, c in enumerate(idx):
            rec[j, n] = u[c]
        Si = [S_eje(u, e) for e in range(3)]
        Sa = sum(a[e] * Si[e] for e in range(3))
        Lu = Sa + (sum(a[e] * S_eje(Si[e], e) for e in range(3)) - sum(a[e] * S_eje(Sa, e) for e in range(3))) / 12
        un = u - Lu / 2 if um is None else 2 * u - um - Lu
        um, u = u, un
    t = np.arange(pasos) * dt
    centros = [np.array([(c[d] + 0.5) * h[d] for d in range(3)]) for c in idx]
    def serie(pts):
        return np.stack([np.sum(coef[:, None] * phi(L, I, J, K, r)[:, None] * np.cos(2 * np.pi * f[:, None] * t[None]), 0) for r in pts])
    return t, dt, rec, serie(centros), serie(xr)


def espectro(t, dt, x, fr):
    w = np.ones_like(t); m = t > T_FIN - 0.012
    w[m] = np.cos(0.5 * np.pi * (t[m] - (T_FIN - 0.012)) / 0.012)
    return (x * w) @ np.exp(-2j * np.pi * np.outer(t, fr)) * dt


def medir(t, dt, rec, ref):
    fr = np.arange(BANDA[0], BANDA[1] + 1, 2.0)
    X = [espectro(t, dt, r, fr) for r in rec]
    R = [espectro(t, dt, r, fr) for r in ref]
    lv, ph = [], []
    for x, r in zip(X, R):
        ok = abs(r) > abs(r).max() * 10 ** (-35 / 20)
        lv += list(abs(20 * np.log10(abs(x[ok]) / abs(r[ok])))); ph += list(abs(np.angle(x[ok] * np.conj(r[ok]), deg=True)))
    ok = (abs(R[0]) > abs(R[0]).max() * 10 ** (-35 / 20)) & (abs(R[1]) > abs(R[1]).max() * 10 ** (-35 / 20))
    dif = np.angle((X[1] / X[0])[ok] * np.conj((R[1] / R[0])[ok]), deg=True)
    return dict(nivel_db=round(float(np.mean(lv)), 3), fase_grados=round(float(np.mean(ph)), 2),
                fase_entre_asientos_grados=round(float(np.mean(abs(dif))), 2))


res = []
for L in CAJAS:
    L = np.array(L)
    N = np.round(L / H0).astype(int)
    xs = np.array(FRAC_F) * L
    xr = [np.array(r) * L for r in FRAC_R]
    fila = dict(caja_m=L.tolist(), celdas=N.tolist(), caja_redondeada_m=(N * H0).round(3).tolist())
    for nombre, h in (('redondeada', [H0] * 3), ('por_eje', (L / N).tolist())):
        t, dt, rec, ref_c, ref_r = simular(L, N, h, xs, xr)
        fila[nombre] = medir(t, dt, rec, ref_c)                 # oyente en el centro de su celda
        fila[nombre + '_oyente_sin_interpolar'] = medir(t, dt, rec, ref_r)   # celda más cercana a la posición real
    res.append(fila); print(fila)
media = {k: {m: round(float(np.mean([r[k][m] for r in res])), 3) for m in res[0]['por_eje']} for k in ('redondeada', 'por_eje', 'redondeada_oyente_sin_interpolar', 'por_eje_oyente_sin_interpolar')}
print('media', media)
(OUT / 'v4_paso_por_eje.json').write_text(json.dumps(dict(banda_hz=BANDA, operador='25 puntos', casos=res, media=media), indent=1, ensure_ascii=False))
