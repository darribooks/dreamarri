"""Ensayo 39 · V4 · La regla de dispersión de BRAS a partir de la profundidad característica.

BRAS da para cada superficie un coeficiente de dispersión por tercios (fila 3 de cada CSV) y una
«profundidad característica» h en su ficha. Hipótesis, leída de los valores: s(f) = mín(0,99,
máx(0,05, a·√(h·f/c))) con a = 0,5 y c = 343 m/s. Se comprueba en todas las superficies con h conocida
y se ajustan a, el exponente y el tope para ver si la regla es exacta o aproximada.
"""
import json, os, re
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

AQUI = Path(__file__).resolve().parents[1]
CSV = Path(os.environ.get('BRAS_SUPERFICIES', AQUI / 'datos' / 'bras_superficies'))
DESCR = Path(os.environ.get('BRAS_FICHAS', AQUI / 'datos' / 'bras_fichas'))
RES = AQUI / 'resultados'; RES.mkdir(exist_ok=True)
C0 = 343.0

prof = {}
for p in sorted(DESCR.glob('mat_*.txt')):
    t = p.read_text(errors='ignore')
    m = re.search(r'Characteristic depths?:(.*?)(?:\n\s*\n|Details|Data files)', t, re.S)
    if not m:
        continue
    bloque = m.group(1)
    pares = re.findall(r'(mat_\w+)\s+([\d.]+)\s*m', bloque)
    if pares:
        prof.update({k: float(v) for k, v in pares})
    else:
        v = re.search(r'([\d.]+)\s*m', bloque)
        if v:
            prof[p.stem] = float(v.group(1))

filas = []
for p in sorted(CSV.glob('mat_*.csv')):
    nombre = p.stem
    base = re.sub(r'_(\d\d)deg.*$', '', nombre)
    base = base.replace('_structured', '_structured').replace('_plane', '_plane')
    h = prof.get(nombre, prof.get(base, prof.get(re.sub(r'_(plane|structured)$', r'_\1', base))))
    if h is None:
        continue
    a = np.loadtxt(p, delimiter=',')
    filas.append((nombre, h, a[0], a[2]))
print('superficies con h:', len(filas), sorted({(n, h) for n, h, _, _ in filas})[:40])


def regla(f, h, a=0.5, b=0.5, smin=0.05, smax=0.99):
    return np.clip(a * (h * f / C0) ** b, smin, smax)


err = {n: float(np.max(np.abs(regla(f, h) - s))) for n, h, f, s in filas}
todos = np.concatenate([regla(f, h) - s for n, h, f, s in filas])


def res(x):
    a, b, smax = x
    return np.concatenate([regla(f, h, a, b, 0.05, smax) - s for n, h, f, s in filas])


fit = least_squares(res, [0.5, 0.5, 1.0], bounds=([0.1, 0.2, 0.3], [2.0, 1.0, 1.0]))
out = dict(c=C0, superficies=len(filas), profundidades={n: h for n, h, _, _ in filas},
           regla='s = mín(0,99; máx(0,05; 0,5·√(h·f/c)))',
           error_max_por_superficie=dict(sorted(err.items(), key=lambda t: -t[1])),
           error_max_global=round(float(np.max(np.abs(todos))), 4), error_medio_global=round(float(np.mean(np.abs(todos))), 5),
           ajuste_libre=dict(a=round(float(fit.x[0]), 4), exponente=round(float(fit.x[1]), 4), tope=round(float(fit.x[2]), 4),
                             error_max=round(float(np.max(np.abs(fit.fun))), 4)))
print(json.dumps({k: v for k, v in out.items() if k != 'profundidades'}, indent=1, ensure_ascii=False))
(RES / 'v4_dispersion_bras.json').write_text(json.dumps(out, indent=1, ensure_ascii=False))
