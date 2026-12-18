"""Experimento 2: en el cruce (2-5 kHz) el 8020c se modela mejor como dos fuentes (woofer y tweeter)
que como un punto con directividad. Mismo número de coeficientes en ambos modelos.
Uso: python exp2_dos_fuentes.py <MPS csv> <carpeta resultados>"""
import sys, os, json
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'herramientas'))
sys.path.insert(0, os.path.dirname(__file__))
import cargar_bras as cb
from exp1_directividad import Y, fibonacci, nearest, errores, C, R

def fase_desde(u, r0, k):
    d = np.linalg.norm(R * u - r0, axis=1)
    return np.exp(-1j * k * (d - R)) * (R / d)   # propagación desde r0 hasta el micrófono, relativa a R

def ajuste_dos(Hk, u, rw, rt, k, Ns, reg=1e-6):
    A = np.hstack([fase_desde(u, rw, k)[:, None] * Y(u, Ns), fase_desde(u, rt, k)[:, None] * Y(u, Ns)])
    AH = A.conj().T
    return np.linalg.solve(AH @ A + reg * np.eye(A.shape[1]), AH @ Hk)

def pred_dos(c, u, rw, rt, k, Ns):
    A = np.hstack([fase_desde(u, rw, k)[:, None] * Y(u, Ns), fase_desde(u, rt, k)[:, None] * Y(u, Ns)])
    return A @ c

def main(path, out):
    f, P, T, H = cb.cargar(path)
    u = cb.direcciones(P, T)
    i_fit = nearest(u, fibonacci(1800)); i_test = nearest(u, fibonacci(1740, 0.5), exclude=set(i_fit))
    rt0 = np.array([-0.027, 0.0, 0.069])          # centro del tweeter, del experimento 1 (5-16 kHz)
    rw0 = rt0 - np.array([0.0, 0.0, 0.110])        # woofer 11 cm por debajo (BRAS)
    Ns, N1 = 6, 9                                  # 2 x 49 = 98 coeficientes frente a 100
    res = {}
    for fb in [2000, 2500, 3150, 4000, 5000]:
        kb = list(f).index(fb); k = 2 * np.pi * fb / C
        Hk = H[:, kb] / H[(T == 0), kb][0]
        def coste(x):
            rw, rt = x[:3], x[3:]
            c = ajuste_dos(Hk[i_fit], u[i_fit], rw, rt, k, Ns)
            r = Hk[i_fit] - pred_dos(c, u[i_fit], rw, rt, k, Ns)
            return float(np.sum(np.abs(r) ** 2) / np.sum(np.abs(Hk[i_fit]) ** 2))
        opt = minimize(coste, np.r_[rw0, rt0], method='Nelder-Mead', options={'maxiter': 1500, 'xatol': 1e-4, 'fatol': 1e-8})
        rw, rt = opt.x[:3], opt.x[3:]
        e2 = errores(Hk[i_test], pred_dos(ajuste_dos(Hk[i_fit], u[i_fit], rw, rt, k, Ns), u[i_test], rw, rt, k, Ns), T[i_test])
        # un solo centro con su mejor posición (mismo criterio) y 100 coeficientes
        def coste1(r0):
            A = fase_desde(u[i_fit], r0, k)[:, None] * Y(u[i_fit], N1)
            c = np.linalg.lstsq(A, Hk[i_fit], rcond=None)[0]
            return float(np.sum(np.abs(Hk[i_fit] - A @ c) ** 2) / np.sum(np.abs(Hk[i_fit]) ** 2))
        o1 = min((minimize(coste1, x0, method='Nelder-Mead', options={'maxiter': 800}) for x0 in (rt0, rw0, (rt0 + rw0) / 2)), key=lambda r: r.fun)
        A1 = lambda uu: fase_desde(uu, o1.x, k)[:, None] * Y(uu, N1)
        c1 = np.linalg.lstsq(A1(u[i_fit]), Hk[i_fit], rcond=None)[0]
        e1 = errores(Hk[i_test], A1(u[i_test]) @ c1, T[i_test])
        res[fb] = {'una_fuente': {'r0_mm': [round(v * 1000, 1) for v in o1.x], 'residuo': o1.fun, 'errores': e1},
                   'dos_fuentes': {'woofer_mm': [round(v * 1000, 1) for v in rw], 'tweeter_mm': [round(v * 1000, 1) for v in rt],
                                   'separacion_mm': round(float(np.linalg.norm(rt - rw)) * 1000, 1), 'residuo': opt.fun, 'errores': e2}}
        print(fb, 'Hz  1 fuente: residuo %.3f' % o1.fun, ' 2 fuentes: residuo %.3f' % opt.fun,
              ' separación %.0f mm' % (np.linalg.norm(rt - rw) * 1000), flush=True)
        for z in e1: print('    %-9s 1 fuente %5.2f dB %5.1f°   2 fuentes %5.2f dB %5.1f°' % (z, *e1[z], *e2[z]))
    json.dump(res, open(os.path.join(out, 'exp2_dos_fuentes.json'), 'w'), indent=1)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
