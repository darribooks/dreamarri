"""Experimento 2b: dos fuentes con la geometría real fija (11 cm en vertical); solo se ajusta la
posición del conjunto (x, z). Uso: python exp2b_dos_fuentes_rigidas.py <MPS csv> <carpeta resultados>"""
import sys, os, json
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'herramientas'))
sys.path.insert(0, os.path.dirname(__file__))
import cargar_bras as cb
from exp1_directividad import Y, fibonacci, nearest, errores, C
from exp2_dos_fuentes import ajuste_dos, pred_dos

SEP = np.array([0.0, 0.0, 0.110])

def main(path, out):
    f, P, T, H = cb.cargar(path)
    u = cb.direcciones(P, T)
    i_fit = nearest(u, fibonacci(1800)); i_test = nearest(u, fibonacci(1740, 0.5), exclude=set(i_fit))
    res = {}
    for fb in [2500, 3150, 4000]:
        kb = list(f).index(fb); k = 2 * np.pi * fb / C
        Hk = H[:, kb] / H[(T == 0), kb][0]
        def pos(x): rt = np.array([x[0], 0.0, x[1]]); return rt - SEP, rt
        def coste(x):
            rw, rt = pos(x)
            c = ajuste_dos(Hk[i_fit], u[i_fit], rw, rt, k, 6)
            r = Hk[i_fit] - pred_dos(c, u[i_fit], rw, rt, k, 6)
            return float(np.sum(np.abs(r) ** 2) / np.sum(np.abs(Hk[i_fit]) ** 2))
        o = minimize(coste, [-0.027, 0.069], method='Nelder-Mead', options={'xatol': 1e-4, 'fatol': 1e-8})
        rw, rt = pos(o.x)
        e = errores(Hk[i_test], pred_dos(ajuste_dos(Hk[i_fit], u[i_fit], rw, rt, k, 6), u[i_test], rw, rt, k, 6), T[i_test])
        res[fb] = {'tweeter_mm': [round(v * 1000, 1) for v in rt], 'woofer_mm': [round(v * 1000, 1) for v in rw], 'residuo': o.fun, 'errores': e}
        print(fb, 'Hz  tweeter', res[fb]['tweeter_mm'], 'woofer', res[fb]['woofer_mm'], 'residuo %.3f' % o.fun, flush=True)
        for z in e: print('    %-9s %5.2f dB %5.1f°' % (z, *e[z]))
    json.dump(res, open(os.path.join(out, 'exp2b_dos_fuentes_rigidas.json'), 'w'), indent=1)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
