"""Experimento 1: directividad del Genelec 8020c (BRAS) en armónicos esféricos con spaudiopy.

Reproduce el esquema del ensayo 32 (ajuste con 1.800 direcciones, comprobación con 1.740 distintas)
y compara el ajuste con el origen de BRAS frente al ajuste con el origen en el centro acústico
estimado. Uso: python exp1_directividad.py <ruta MPS csv> <carpeta resultados>
"""
import sys, json, os
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'herramientas'))
import cargar_bras as cb
import spaudiopy as spa

C, R = 343.0, 2.0  # velocidad del sonido (m/s) y distancia de medida (m)

def fibonacci(n, giro=0.0):
    i = np.arange(n) + 0.5
    z = 1 - 2 * i / n
    az = np.pi * (1 + 5 ** 0.5) * i + giro
    r = np.sqrt(1 - z ** 2)
    return np.stack([r * np.cos(az), r * np.sin(az), z], 1)

def nearest(grid, pts, exclude=()):
    sim = pts @ grid.T
    idx = []
    usados = set(exclude)
    for row in sim:
        for j in np.argsort(-row)[:20]:
            if j not in usados:
                idx.append(j); usados.add(j); break
    return np.array(idx)

def Y(u, N):
    azi = np.arctan2(u[:, 1], u[:, 0])
    colat = np.arccos(np.clip(u[:, 2], -1, 1))
    return spa.sph.sh_matrix(N, azi, colat, 'complex')

def trasladar(Hk, u, r0, k):
    """Datos medidos a R desde el origen BRAS -> directividad vista desde r0 (centro acústico)."""
    d = np.linalg.norm(R * u - r0, axis=1)
    return Hk * np.exp(1j * k * (d - R)) * (d / R)

def ajustar(Hk, u_fit, N, reg=1e-6):
    A = Y(u_fit, N)
    AH = A.conj().T
    return np.linalg.solve(AH @ A + reg * np.eye(A.shape[1]), AH @ Hk)

def errores(H_true, H_est, T):
    lvl = np.abs(20 * np.log10(np.abs(H_est) / np.abs(H_true)))
    ph = np.degrees(np.abs(np.angle(H_est / H_true)))
    zonas = {'frontal': T <= 30, 'lateral': (T >= 60) & (T <= 120), 'posterior': T >= 150}
    return {z: (float(np.median(lvl[m])), float(np.median(ph[m]))) for z, m in zonas.items()}

def centro(Hk, u, k, N_bajo=6):
    """r0 que concentra la directividad en órdenes bajos (Ben Hagai et al., JASA 2011)."""
    A = Y(u, N_bajo); pinv = np.linalg.pinv(A)
    def coste(r0):
        Hc = trasladar(Hk, u, r0, k)
        res = Hc - A @ (pinv @ Hc)
        return float(np.sum(np.abs(res) ** 2) / np.sum(np.abs(Hc) ** 2))
    mejores = min((minimize(coste, x0, method='Nelder-Mead', options={'xatol': 1e-4, 'fatol': 1e-7, 'maxiter': 800})
                   for x0 in ([0, 0, 0], [-0.03, 0, 0.03], [-0.03, 0, -0.03])), key=lambda r: r.fun)
    return mejores.x, mejores.fun, coste(np.zeros(3))

def main(path, out):
    f, P, T, H = cb.cargar(path)
    u = cb.direcciones(P, T)
    i_fit = nearest(u, fibonacci(1800))
    i_test = nearest(u, fibonacci(1740, giro=0.5), exclude=set(i_fit))
    bandas = [500, 1000, 2000, 3150, 5000, 8000, 12500, 16000]
    ordenes = [5, 10, 15, 20, 25]
    res = {'n_fit': int(len(i_fit)), 'n_test': int(len(i_test)), 'bandas': {}}
    for fb in bandas:
        kb = list(f).index(fb); k = 2 * np.pi * fb / C
        Hk = H[:, kb] / H[(T == 0), kb][0]  # relativo al eje
        r0, c_r0, c_0 = centro(Hk[i_fit], u[i_fit], k)
        Hc = trasladar(Hk, u, r0, k)
        fila = {'r0_mm': [round(float(x) * 1000, 1) for x in r0], 'residuo_orden6_origen': c_0, 'residuo_orden6_centro': c_r0, 'por_orden': {}}
        for N in ordenes:
            e0 = errores(Hk[i_test], Y(u[i_test], N) @ ajustar(Hk[i_fit], u[i_fit], N), T[i_test])
            ec = errores(Hc[i_test], Y(u[i_test], N) @ ajustar(Hc[i_fit], u[i_fit], N), T[i_test])
            fila['por_orden'][N] = {'origen_bras': e0, 'centro_acustico': ec}
        res['bandas'][fb] = fila
        print(fb, 'Hz  r0 (mm) =', fila['r0_mm'], ' residuo orden 6: %.3f -> %.3f' % (c_0, c_r0), flush=True)
    json.dump(res, open(os.path.join(out, 'exp1_directividad.json'), 'w'), indent=1)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
