"""Revisión · V1 · Operador de 25 puntos (estudios 35, 36 y 41 de Codex).

Comprobación independiente, sin usar su código:
  1. Símbolo del esquema de salto de rana con λ² = 1/3:
       7 puntos:  L̂ = S,                     S = Σ dᵢ,  dᵢ = 4 sen²(kᵢh/2)
       25 puntos: L̂ = S + (Σ dᵢ² − S²/3)/12
     Dispersión: 4 sen²(ωΔt/2) = λ² L̂. Error de velocidad de fase en 2050 direcciones
     (espiral de Fibonacci) a 4–32 celdas por longitud de onda, y orden de convergencia.
  2. Estabilidad con contornos rígidos. Con Sᵢ = laplaciano de los enlaces abiertos del eje i
     en una malla con huecos, se construye L = S + (Σ Sᵢ² − S²/3)/12 como matriz y se comprueba
     que 0 ≤ λ² L ≤ 4 (condición del salto de rana), y la identidad
     Σ Sᵢ² − S²/3 = Σ (Sᵢ − S/3)² aunque los Sᵢ no conmuten.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import RES, GENELEC, HAMILTON, DESFASE_ANILLO

import json
from pathlib import Path
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

OUT = RES
LAM2 = 1 / 3


def simbolo(kx, ky, kz, orden):
    d = 4 * np.sin(np.stack([kx, ky, kz]) / 2) ** 2
    S = d.sum(0)
    return S if orden == 2 else S + ((d ** 2).sum(0) - S ** 2 / 3) / 12


# ---------- 1. dispersión ----------
n = 2048
i = np.arange(n)
zc = (i + 0.5) / (n / 2) - 1
th = np.pi * (3 - np.sqrt(5)) * i
dirs = np.vstack([[1, 0, 0], [1, 1, 1] / np.sqrt(3), np.c_[np.sqrt(1 - zc ** 2) * np.cos(th), np.sqrt(1 - zc ** 2) * np.sin(th), zc]])
disp = []
for orden in (2, 4):
    for ppw in (4, 5, 6, 8, 10, 16, 32):
        K = 2 * np.pi / ppw
        L = simbolo(*(K * dirs.T), orden)
        w = 2 * np.arcsin(np.sqrt(LAM2 * L) / 2)          # ωΔt
        err = abs(w / (np.sqrt(LAM2) * K) - 1) * 100
        disp.append(dict(orden=orden, ppw=ppw, media=round(float(err.mean()), 4), max=round(float(err.max()), 4),
                         eje=round(float(err[0]), 4), diagonal=round(float(err[1]), 4)))
pend = {o: float(np.log2([r['max'] for r in disp if r['orden'] == o and r['ppw'] == 16][0] /
                         [r['max'] for r in disp if r['orden'] == o and r['ppw'] == 32][0])) for o in (2, 4)}
# máximo del símbolo en toda la zona de Brillouin
g = np.linspace(0, np.pi, 81)
KX, KY, KZ = np.meshgrid(g, g, g, indexing='ij')
smax = {o: float(simbolo(KX, KY, KZ, o).max()) for o in (2, 4)}
print('dispersión 6 ppw', [r for r in disp if r['ppw'] == 6], 'pendientes', pend, 'máx símbolo', smax)


# ---------- 2. estabilidad con contornos ----------
def laplaciano_eje(mask, eje):
    """Laplaciano positivo de los enlaces aire–aire a lo largo de `eje` (paredes rígidas)."""
    idx = -np.ones(mask.shape, int); idx[mask] = np.arange(mask.sum())
    a = np.take(mask, range(mask.shape[eje] - 1), axis=eje) & np.take(mask, range(1, mask.shape[eje]), axis=eje)
    i0 = np.take(idx, range(mask.shape[eje] - 1), axis=eje)[a]
    i1 = np.take(idx, range(1, mask.shape[eje]), axis=eje)[a]
    N = mask.sum()
    D = sp.csr_matrix((np.r_[np.ones(len(i0)), -np.ones(len(i0))], (np.r_[np.arange(len(i0)), np.arange(len(i0))], np.r_[i0, i1])), shape=(len(i0), N))
    return (D.T @ D).tocsr()


rng = np.random.default_rng(7)
estab = []
for caso in range(4):
    shape = (14, 12, 10)
    mask = np.ones(shape, bool)
    if caso >= 1:                                   # obstáculos y huecos aleatorios
        for _ in range(6 * caso):
            c = rng.integers(0, shape); s = rng.integers(1, 4, 3)
            mask[c[0]:c[0] + s[0], c[1]:c[1] + s[1], c[2]:c[2] + s[2]] = False
    Si = [laplaciano_eje(mask, e) for e in range(3)]
    S = Si[0] + Si[1] + Si[2]
    C = (Si[0] @ Si[0] + Si[1] @ Si[1] + Si[2] @ Si[2]) - (S @ S) / 3
    C2 = sum((s_ - S / 3) @ (s_ - S / 3) for s_ in Si)
    L = (S + C / 12).toarray()
    ev = np.linalg.eigvalsh(LAM2 * (L + L.T) / 2)
    conm = float(abs((Si[0] @ Si[1] - Si[1] @ Si[0])).max())
    estab.append(dict(caso=caso, celdas_aire=int(mask.sum()), identidad_error=float(abs(C - C2).max()),
                      simetria_error=float(abs(L - L.T).max()), lam2L_min=round(float(ev.min()), 10),
                      lam2L_max=round(float(ev.max()), 6), no_conmutan=conm > 0))
    print(estab[-1])

(OUT / 'v1_operador.json').write_text(json.dumps(dict(dispersion=disp, pendientes=pend, max_simbolo=smax, estabilidad=estab),
                                                  indent=1, ensure_ascii=False))
