"""E4 · Exporta coeficientes (8030C, orden 10, respecto del centro acústico) y valores de control
para comprobar la implementación en JavaScript. Se guardan en tmp/ (datos derivados, no se suben)."""
import sys, json
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import *
TMP = Path(__file__).resolve().parents[1] / 'tmp'
A, E, Hf, _ = carga_8030c(corregir=True)
f = np.fft.rfftfreq(NFFT, 1 / FS)
CENTRO = np.array([0.065, 0.0, 0.045])
V = vec(A, E); w = np.cos(E)
ai, ei = np.meshgrid(np.arange(72), np.arange(37), indexing='ij')
tr = (ai % 2 == 0) & (ei % 2 == 0) & (ei > 0) & (ei < 36) | ((ai == 0) & ((ei == 0) | (ei == 36)))
doce = bins(200 * 2 ** (np.arange(0, np.log2(16000 / 200) * 12 + 1) / 12))[0]
for nombre, sel in [('bins', (f >= 200) & (f <= 16000)), ('tercios', np.isin(np.arange(len(f)), bins(TERCIOS)[0])),
                    ('doceavos', np.isin(np.arange(len(f)), doce))]:
    for N in [6, 10, 14]:
        Y = sh_matriz(V[tr], N)
        c = ajuste_sh(Y, trasladar(Hf[tr][:, sel], V[tr], f[sel], CENTRO), w[tr])   # (Q, F)
        d = dict(orden=N, frecuencias=f[sel].tolist(), centro=CENTRO.tolist(),
                 re=c.T.real.astype(np.float32).ravel().tolist(), im=c.T.imag.astype(np.float32).ravel().tolist())
        if nombre != 'bins' or N == 10:
            rng = np.random.default_rng(1)
            u = rng.normal(size=(50, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True)
            ref = restaurar(sh_matriz(u, N) @ c, u, f[sel], CENTRO)
            d['control'] = dict(dirs=u.tolist(), re=ref.real.tolist(), im=ref.imag.tolist())
        (TMP / f'coef_{nombre}_N{N}.json').write_text(json.dumps(d))
        print(nombre, N, 'F =', sel.sum(), 'Q =', (N + 1) ** 2)
