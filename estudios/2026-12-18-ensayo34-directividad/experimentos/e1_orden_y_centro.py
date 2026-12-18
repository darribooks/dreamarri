"""E1 · ¿Qué orden de armónicos esféricos necesita la directividad completa del 8030C y cuánto
ayuda el centro acústico? Entrena con la rejilla de 10° y evalúa en las direcciones intermedias
(5°) que no se usan. Compara con una tabla como la del motor (tercios de octava + un retardo por
dirección, interpolación bilineal) y con el vecino más cercano complejo."""
import sys, json, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import *

OUT = Path(__file__).resolve().parents[1] / 'resultados'
OUT.mkdir(exist_ok=True)
ORDENES = [2, 4, 6, 8, 10, 12, 14]

VARIANTE = sys.argv[1] if len(sys.argv) > 1 else 'original'
A, E, Hfull, _ = carga_8030c(corregir=VARIANTE == 'corregida')
kb, fb = bins(TERCIOS)
H = Hfull[:, :, kb]                                   # (72, 37, F)
ai, ei = np.meshgrid(np.arange(72), np.arange(37), indexing='ij')
V = vec(A, E)
w = np.cos(E)
w[:, [0, 36]] = w[:, [1]].mean() / 4                   # polos repetidos: peso pequeño

# Entrenamiento: rejilla de 10° en toda la esfera (la mitad derecha es copia simétrica).
tr = (ai % 2 == 0) & (ei % 2 == 0)
tr[:, 0] = tr[:, 36] = False
tr[0, 0] = tr[0, 36] = True                           # un solo punto por polo
# Prueba: lado medido (0..180°), direcciones no usadas, sin polos.
te = (ai <= 36) & ~((ai % 2 == 0) & (ei % 2 == 0)) & (ei > 0) & (ei < 36)
Vtr, Htr, wtr = V[tr], H[tr], w[tr]
Vte, Hte, wte = V[te], H[te], w[te]
print('entrenamiento', tr.sum(), 'prueba', te.sum())

res = dict(variante=VARIANTE, frecuencias=fb.tolist(), n_entrenamiento=int(tr.sum()), n_prueba=int(te.sum()), metodos={})

def guarda(nombre, pred, extra=None):
    m = metricas(pred, Hte, wte)
    d = {k: np.round(v, 3).tolist() for k, v in m.items()}
    if extra:
        d.update(extra)
    res['metodos'][nombre] = d
    return m

# 1. Vecino más cercano complejo en la rejilla de 10°.
ia = np.round(ai[te] / 2).astype(int) * 2 % 72
ie = np.round(ei[te] / 2).astype(int) * 2
guarda('vecino_10', H[ia, ie])

# 2. Tabla tipo motor: nivel por tercio y un retardo por dirección, interpolación bilineal.
f_all = np.fft.rfftfreq(NFFT, 1 / FS)
def nivel_tercio(Hd):
    out = []
    for c in TERCIOS:
        m = (f_all >= c / 2 ** (1 / 6)) & (f_all <= c * 2 ** (1 / 6))
        out.append(10 * np.log10(np.mean(abs(Hd[..., m]) ** 2, -1)))
    return np.stack(out, -1)
def retardo(Hd):
    peso = np.clip((f_all - 350) / 450, 0, 1) * np.clip((6200 - f_all) / 1400, 0, 1)
    z = Hd * peso
    z = z / np.maximum(abs(z), 0.04 * abs(z).max(-1, keepdims=True))
    corr = np.fft.irfft(z, n=NFFT, axis=-1)
    lags = np.arange(-22, 56)
    sub = corr[..., lags % NFFT]
    p = sub.argmax(-1)
    pk = lags[p]
    a0 = np.take_along_axis(corr, ((pk - 1) % NFFT)[..., None], -1)[..., 0]
    a1 = np.take_along_axis(corr, (pk % NFFT)[..., None], -1)[..., 0]
    a2 = np.take_along_axis(corr, ((pk + 1) % NFFT)[..., None], -1)[..., 0]
    off = 0.5 * (a0 - a2) / np.minimum(-1e-14, a0 - 2 * a1 + a2)
    return (pk + np.clip(off, -.5, .5)) / FS
L10 = nivel_tercio(Hfull[::2, ::2])                   # (36, 19, F) solo rejilla de 10°
T10 = retardo(Hfull[::2, ::2])
def bilineal(G, a, e):
    u, v = a / 2.0, e / 2.0
    i0, j0 = np.floor(u).astype(int), np.floor(v).astype(int)
    j0 = np.minimum(j0, 17)
    x, y = (u - i0)[..., None], (v - j0)[..., None]
    i1 = (i0 + 1) % 36
    g = lambda i, j: G[i % 36, j]
    sq = lambda q: q if q.ndim == 2 else q
    return ((1 - x) * ((1 - y) * g(i0, j0) + y * g(i0, j0 + 1)) + x * ((1 - y) * g(i1, j0) + y * g(i1, j0 + 1)))
lv = bilineal(L10, ai[te], ei[te])
tv = bilineal(T10[..., None], ai[te], ei[te])[..., 0]
pred_tabla = 10 ** (lv / 20) * np.exp(-2j * np.pi * fb[None, :] * tv[:, None])
guarda('tabla_motor', pred_tabla, dict(nota='niveles por tercio y un retardo por dirección (como esfera8030.js)'))
guarda('tabla_motor_sin_fase', 10 ** (lv / 20) + 0j)

# 3. Armónicos esféricos desde el origen de medida.
t0 = time.time()
Ys = {N: (sh_matriz(Vtr, N), sh_matriz(Vte, N)) for N in ORDENES}
for N in ORDENES:
    Ytr, Yte = Ys[N]
    c = ajuste_sh(Ytr, Htr, wtr)
    guarda(f'sh{N}_origen', Yte @ c, dict(coeficientes=(N + 1) ** 2))

# 4. Centro acústico por frecuencia: búsqueda en el plano de simetría con orden 6.
Y6tr = sh_matriz(Vtr, 6)
xs = np.arange(-0.05, 0.2001, 0.005)
zs = np.arange(-0.15, 0.1501, 0.005)
CC = np.array([[x, 0, z] for x in xs for z in zs])     # candidatos de centro
orden6 = np.concatenate([[n] * (2 * n + 1) for n in range(7)])
A6 = (Y6tr * wtr[:, None]).T @ Y6tr
A6 = A6 + np.trace(A6) / A6.shape[0] * 1e-3 * np.diag(1 + orden6 * (orden6 + 1.0))
Proy = Y6tr @ np.linalg.solve(A6, (Y6tr * wtr[:, None]).T)   # proyector ponderado
centros = []
for i, f in enumerate(fb):
    k = 2 * np.pi * f / C
    Hc = Htr[:, [i]] * np.exp(-1j * k * (Vtr @ CC.T))           # (dir, candidatos)
    resid = Hc - Proy @ Hc
    r = (wtr[:, None] * abs(resid) ** 2).sum(0) / (wtr[:, None] * abs(Hc) ** 2).sum(0)
    centros.append(CC[np.argmin(r)])
centros = np.array(centros)
res['centros_mm'] = np.round(centros * 1000, 1).tolist()
for N in ORDENES:
    Ytr, Yte = Ys[N]
    pred = np.empty_like(Hte)
    for i, f in enumerate(fb):
        h = trasladar(Htr[:, [i]], Vtr, np.array([f]), centros[i])
        coef = ajuste_sh(Ytr, h, wtr)
        pred[:, [i]] = restaurar(Yte @ coef, Vte, np.array([f]), centros[i])
    guarda(f'sh{N}_centro', pred, dict(coeficientes=(N + 1) ** 2))
# 5. Solo módulo (energía): armónicos sobre el nivel en dB, sin fase. Útil para la parte alta.
for N in [6, 10, 14]:
    Ytr, Yte = Ys[N]
    c = ajuste_sh(Ytr, db(Htr), wtr)
    guarda(f'sh{N}_modulo', 10 ** ((Yte @ c) / 20) + 0j, dict(coeficientes=(N + 1) ** 2, nota='solo nivel'))
res['segundos'] = round(time.time() - t0, 1)

# Resumen por zonas de frecuencia.
zonas = {'250-1000': (fb >= 250) & (fb <= 1000), '1250-5000': (fb >= 1250) & (fb <= 5000),
         '6300-16000': (fb >= 6300)}
res['resumen'] = {m: {z: dict(nmse_db=round(float(np.mean(np.array(d['nmse_db'])[s])), 2),
                              nivel=round(float(np.mean(np.array(d['nivel'])[s])), 2),
                              fase=round(float(np.mean(np.array(d['fase'])[s])), 1))
                      for z, s in zonas.items()} for m, d in res['metodos'].items()}
(OUT / f'e1_orden_y_centro_{VARIANTE}.json').write_text(json.dumps(res, indent=1, ensure_ascii=False))
for m, d in res['resumen'].items():
    print(f'{m:22s}', '  '.join(f"{z}: {v['nmse_db']:6.1f} dB {v['nivel']:4.2f} dB {v['fase']:5.1f}°" for z, v in d.items()))
print('centros (mm) por tercio:', [tuple(c) for c in res['centros_mm']])
