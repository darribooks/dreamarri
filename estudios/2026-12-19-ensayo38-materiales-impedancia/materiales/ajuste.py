"""Ajuste de los parámetros libres de un material a su absorción publicada por octavas.

Se ajusta la α estadística (fórmula de Paris, con reacción extendida en las capas de fluido)
promediada en cada octava de 125 Hz a 4 kHz frente a la α publicada recortada a 1. Los parámetros
se buscan en escala logarítmica dentro de sus límites, con una regularización débil hacia el valor
inicial para que la solución no se escape cuando dos parámetros se compensan.
"""
import copy
import numpy as np
from scipy.optimize import least_squares
from . import modelos as M

OCT = [125, 250, 500, 1000, 2000, 4000]


def sustituir(obj, valores):
    if isinstance(obj, dict):
        return {k: sustituir(v, valores) for k, v in obj.items()}
    if isinstance(obj, list):
        return [sustituir(v, valores) for v in obj]
    if isinstance(obj, str) and obj.startswith('$'):
        return valores[obj[1:]]
    return obj


def alfa_octavas(mat, octavas=OCT):
    """α estadística media por octava (9 puntos por octava)."""
    out = []
    for o in octavas:
        ff = o * 2 ** np.linspace(-0.5, 0.5, 9)
        out.append(M.respuesta(mat, ff)['alfa_est'].mean())
    return np.array(out)


def ajustar(mat, lam=0.02, guardados=None):
    """Devuelve una copia del material con capas numéricas y el informe del ajuste. Sin α publicada
    (archivo privado ausente) usa los parámetros guardados de un ajuste anterior."""
    m = copy.deepcopy(mat)
    if 'ajuste' not in mat:
        m['capas'] = mat.get('capas', [])
        return m, None
    if 'alfa_publicada' not in mat:
        if not guardados or mat['id'] not in guardados:
            raise RuntimeError(f"{mat['id']}: falta la α publicada y no hay parámetros guardados")
        g = guardados[mat['id']]
        m['capas'] = sustituir(mat['capas'], g['parametros'])
        m['paralelo'] = sustituir(mat.get('paralelo', []), g['parametros'])
        return m, dict(g, guardado=True)
    nombres = list(mat['ajuste'])
    lo = np.log10([mat['ajuste'][n][0] for n in nombres])
    hi = np.log10([mat['ajuste'][n][1] for n in nombres])
    x0 = np.log10([mat['ajuste'][n][2] for n in nombres])
    objetivo = np.minimum(np.array([mat['alfa_publicada'][o] for o in OCT]), 1.0)

    def res(x):
        val = dict(zip(nombres, 10 ** x))
        mm = dict(mat, capas=sustituir(mat['capas'], val), paralelo=sustituir(mat.get('paralelo', []), val))
        return np.r_[alfa_octavas(mm) - objetivo, lam * (x - x0)]

    mejor = None
    for arranque in [x0, lo + 0.25 * (hi - lo), lo + 0.75 * (hi - lo)]:
        r = least_squares(res, np.clip(arranque, lo + 1e-9, hi - 1e-9), bounds=(lo, hi), x_scale=1.0)
        if mejor is None or r.cost < mejor.cost:
            mejor = r
    val = {n: float(10 ** v) for n, v in zip(nombres, mejor.x)}
    m['capas'] = sustituir(mat['capas'], val)
    m['paralelo'] = sustituir(mat.get('paralelo', []), val)
    m['parametros_ajustados'] = val
    modelo = alfa_octavas(m)
    informe = dict(parametros=val, alfa_modelo=dict(zip(OCT, np.round(modelo, 4).tolist())),
                   error_medio=float(np.mean(np.abs(modelo - objetivo))),
                   error_max=float(np.max(np.abs(modelo - objetivo))),
                   en_limite=[n for n, v, l, h in zip(nombres, mejor.x, lo, hi) if v - l < 0.02 or h - v < 0.02])
    return m, informe
