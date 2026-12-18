"""E4b · ¿Basta con guardar la directividad en tercios o sextos de octava y repartirla después a
todas las frecuencias? Se interpola nivel (dB) y fase (desenrollada, ya referida al centro
acústico) entre puntos y se compara con el ajuste en cada frecuencia, en direcciones no usadas."""
import sys, json
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import *
OUT = Path(__file__).resolve().parents[1] / 'resultados'
A, E, Hf, _ = carga_8030c(corregir=True)
f = np.fft.rfftfreq(NFFT, 1 / FS)
CENTRO = np.array([0.065, 0.0, 0.045])
V = vec(A, E); w = np.cos(E)
ai, ei = np.meshgrid(np.arange(72), np.arange(37), indexing='ij')
tr = (ai % 2 == 0) & (ei % 2 == 0) & (ei > 0) & (ei < 36) | ((ai == 0) & ((ei == 0) | (ei == 36)))
te = (ai <= 36) & ~((ai % 2 == 0) & (ei % 2 == 0)) & (ei > 0) & (ei < 36)
sel = (f >= 200) & (f <= 5000)
fs_ = f[sel]
Y, Yt = sh_matriz(V[tr], 10), sh_matriz(V[te], 10)
Htr_c = trasladar(Hf[tr][:, sel], V[tr], fs_, CENTRO)
todo = Yt @ ajuste_sh(Y, Htr_c, w[tr])                                  # referido al centro
verdad = trasladar(Hf[te][:, sel], V[te], fs_, CENTRO)
res = {'cada_frecuencia': metricas(restaurar(todo, V[te], fs_, CENTRO), Hf[te][:, sel], w[te])}
for nombre, paso in [('tercios', 3), ('sextos', 6), ('doceavos', 12)]:
    fp = 200 * 2 ** (np.arange(0, np.log2(5000 / 200) * paso + 1) / paso)
    kp = np.array([np.argmin(abs(fs_ - x)) for x in fp])
    pts = todo[:, kp]
    lv = np.array([np.interp(np.log(fs_), np.log(fs_[kp]), db(p)) for p in pts])
    ph = np.array([np.interp(np.log(fs_), np.log(fs_[kp]), np.unwrap(np.angle(p))) for p in pts])
    pred = restaurar(10 ** (lv / 20) * np.exp(1j * ph), V[te], fs_, CENTRO)
    res[nombre] = metricas(pred, Hf[te][:, sel], w[te])
    res[nombre]['puntos'] = len(kp)
out = {k: dict(nmse_db=round(float(np.mean(v['nmse_db'])), 2), nivel=round(float(np.mean(v['nivel'])), 2),
               fase=round(float(np.mean(v['fase'])), 1), puntos=v.get('puntos', int(sel.sum())))
       for k, v in res.items()}
(OUT / 'e4b_resolucion_frecuencia.json').write_text(json.dumps(out, indent=1))
for k, v in out.items():
    print(f'{k:16s} {v}')
