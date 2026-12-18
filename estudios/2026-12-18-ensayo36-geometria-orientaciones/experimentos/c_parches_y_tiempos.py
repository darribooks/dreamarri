"""Ensayo 36 · C · Dos comprobaciones de apoyo.

1. Anecoica: en los parches medidos del 8020c fuera de los meridianos (≥ 10° de los planos H y V
   en el sistema «front pole»), ¿cuánto se equivocan la mezcla de niveles y la mezcla compleja?
2. Sala: en CR1, el retraso relativo entre orientaciones del sonido directo, medido frente a
   previsto con la directividad anecoica (pendiente de fase entre 1 y 6 kHz, en muestras).
"""
import json
import sys
from pathlib import Path
import numpy as np
import h5py

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / 'experimentos'))
import a_orientaciones as A  # noqa: E402

f = A.f
BANDAS = A.BANDAS

# ---------- 1. parches anecoicos ----------
parche = ~A.MER
acc = {m: {b: [0.0, 0.0, []] for b in BANDAS} for m in ('omni', 'motor_niveles', 'meridianos_complejo')}
n = 0
for i in np.where(parche)[0]:
    T, P = A.T2[i], A.P2[i]
    t, p = np.radians(T), np.radians(P)
    dist = np.degrees(min(np.arcsin(abs(np.sin(t) * np.sin(p))), np.arcsin(abs(np.sin(t) * np.cos(p)))))
    if dist < 10:
        continue
    n += 1
    loc = A.from_front_pole(np.array(T), np.array(P))
    h = A.HREL[i]
    for m in acc:
        q = A.directividad(m, loc)
        for b in BANDAS:
            s = (f >= b[0]) & (f < b[1])
            acc[m][b][0] += np.sum(abs(q[s] - h[s]) ** 2)
            acc[m][b][1] += np.sum(abs(h[s]) ** 2)
            acc[m][b][2].append(np.mean(abs(A.db(q[s]) - A.db(h[s]))))
anec = {'direcciones': n, 'T_max': float(A.T2[parche].max()),
        'nmse_db': {m: {'%d-%d' % b: round(float(10 * np.log10(v[b][0] / v[b][1])), 1) for b in BANDAS} for m, v in acc.items()},
        'error_nivel_db': {m: {'%d-%d' % b: round(float(np.mean(v[b][2])), 2) for b in BANDAS} for m, v in acc.items()}}
print('anecoica', anec)

# ---------- 2. retrasos entre orientaciones en CR1 ----------
with h5py.File(RAIZ / 'datos' / 'CR1_RIRs_DoorAngle1_Genelec8020c.sofa') as h:
    IR = h['Data.IR'][:].astype(float)
    S = h['EmitterPosition'][:][:, :, 0]; M = h['ReceiverPosition'][:][:, :, 0]; VIEW = h['MeasurementView'][:]
tiempos = []
for m in range(2):
    rec, src = M[m], S[1]
    L = np.linalg.norm(rec - src); u = (rec - src) / L; t0 = L / A.CS
    n0 = int(np.floor((t0 - A.PRE) * A.FS)); n1 = int(np.ceil((t0 + A.POST) * A.FS)); w = A.tukey(n1 - n0)
    X, Pp = [], []
    for o in range(4):
        E = A.ejes(VIEW[o])
        X.append(np.fft.rfft(IR[o, m, 1, n0:n1] * w, n=A.NF))
        hh = A.directividad('meridianos_complejo', E.T @ u) * A.HAX / L * np.exp(-1j * A.k * L)
        Pp.append(np.fft.rfft(np.fft.irfft(hh, n=A.NF)[n0:n1] * w, n=A.NF))
    X, Pp = np.array(X), np.array(Pp)
    ref = int(np.argmax(np.sum(abs(X) ** 2, 1)))
    s = (f >= 1000) & (f < 6000)
    for o in range(4):
        if o == ref:
            continue
        q = (X[o] / X[ref]) / (Pp[o] / Pp[ref])
        ph = np.unwrap(np.angle(q[s])); sl = np.polyfit(f[s], ph, 1)
        T, P = A.front_pole(A.ejes(VIEW[o]).T @ u)
        tiempos.append(dict(receptor=m + 3, orientacion=o + 1, referencia=ref + 1, T=round(float(T), 1),
                            retraso_muestras=round(float(-sl[0] / (2 * np.pi) * A.FS), 2),
                            resto_fase_grados=round(float(np.degrees(np.std(ph - np.polyval(sl, f[s])))), 0)))
print('tiempos', tiempos)
(RAIZ / 'resultados' / 'c_parches_y_tiempos.json').write_text(json.dumps(dict(anecoica=anec, retrasos_CR1=tiempos), indent=1, ensure_ascii=False))
