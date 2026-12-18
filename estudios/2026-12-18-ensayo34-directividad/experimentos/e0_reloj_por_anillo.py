"""E0 · Control de calidad del 8030C: ¿la fase entre direcciones vecinas es física o hay saltos
de reloj entre anillos de medida? Estima un desfase temporal por anillo de elevación con la
llegada del sonido y comprueba cuánto mejora la coherencia entre direcciones vecinas."""
import sys, json
from pathlib import Path
import numpy as np
from scipy.signal import hilbert, resample
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import *
OUT = Path(__file__).resolve().parents[1] / 'resultados'

g = np.load(DATOS / '8030C.npy', mmap_mode='r')
def llegada(ir, up=8):
    x = resample(np.asarray(ir[100:356], float), 256 * up)
    env = abs(hilbert(x))
    return (100 + np.argmax(env > 0.3 * env.max()) / up) / FS
O = np.array([[llegada(g[a, e]) for e in range(37)] for a in range(37)])  # lado medido
# Modelo: O[a,e] = suave(a,e) + d[e]. Con anillos que comparten el polo, el retardo físico varía
# suavemente con e en cada acimut; d[e] es común a todo el anillo. Se estima con la mediana de
# la segunda diferencia en elevación, integrada, sobre acimuts frontales donde la llegada es limpia.
# Modelo conjunto: O[a,e] = S(a,e) + d[e], S suave (armónicos de orden 8) y d un desfase por
# anillo (micrófono del arco). Se resuelve por mínimos cuadrados con d[18] = 0 (anillo del eje).
A, E, Hf, _ = carga_8030c()
kb, fb = bins(TERCIOS)
H = Hf[:, :, kb]
w = np.cos(E)
V = vec(A, E)
lado = (slice(0, 37), slice(None))
nivel = db(H[..., 11])[lado]                            # 3150 Hz
ok = (nivel > -15).ravel()
Ys = sh_matriz(V[lado].reshape(-1, 3), 8)
# Los términos zonales (m = 0) dependen solo de la elevación y se confunden con d[e]. Se dejan los
# zonales suaves (n <= 3) y se penaliza d para que la parte suave en elevación vaya al campo físico.
nm = [(n, m) for n in range(9) for m in range(-n, n + 1)]
Ys = Ys[:, [i for i, (n, m) in enumerate(nm) if m != 0 or n <= 3]]
R = np.zeros((37 * 37, 37)); R[np.arange(37 * 37), np.tile(np.arange(37), 37)] = 1
R = np.delete(R, 18, axis=1)
M = np.hstack([Ys, R])[ok]
ww = np.sqrt(w[lado].ravel()[ok])
lam = 0.3
Mr = np.vstack([M * ww[:, None], np.hstack([np.zeros((36, Ys.shape[1])), np.sqrt(lam) * np.eye(36)])])
br = np.concatenate([O.ravel()[ok] * ww, np.zeros(36)])
sol = np.linalg.lstsq(Mr, br, rcond=None)[0]
d = np.insert(sol[Ys.shape[1]:], 18, 0.0)
resto = O.ravel()[ok] - M @ sol
print('residuo de llegada tras el modelo (us): std', round(float(np.std(resto)) * 1e6, 1))
def rugosidad(X):
    d1 = abs(X[1:37] - X[0:36]) ** 2 * w[1:37, :, None]
    d2 = abs(X[:37, 1:] - X[:37, :-1]) ** 2 * w[:37, 1:, None]
    return 10 * np.log10((d1.sum((0, 1)) + d2.sum((0, 1))) / (abs(X[:37]) ** 2 * w[:37, :, None]).sum((0, 1)))
Hc = H * np.exp(2j * np.pi * fb[None, None, :] * d[None, :, None])
res = dict(desfase_anillo_us=np.round(d * 1e6, 1).tolist(),
           elevaciones=list(range(-90, 91, 5)),
           rugosidad_original_db=np.round(rugosidad(H), 1).tolist(),
           rugosidad_corregida_db=np.round(rugosidad(Hc), 1).tolist(),
           rugosidad_modulo_db=np.round(rugosidad(abs(H) + 0j), 1).tolist(),
           frecuencias=fb.tolist())
np.save(OUT / 'e0_desfase_anillo.npy', d)
(OUT / 'e0_reloj_por_anillo.json').write_text(json.dumps(res, indent=1))
print('desfase por anillo (us):', res['desfase_anillo_us'])
for i in [0, 6, 9, 12, 15, 18]:
    print(f"{fb[i]:6.0f} Hz  original {res['rugosidad_original_db'][i]:5.1f}  corregida {res['rugosidad_corregida_db'][i]:5.1f}  solo módulo {res['rugosidad_modulo_db'][i]:5.1f} dB")
