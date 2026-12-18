"""Ensayo 36 · geometría y caminos especulares de una sala BRAS leída de su modelo SketchUp.

Código propio. Lee las caras con `herramientas/skp_mfc.py`, conserva solo las que llevan un
material acústico de BRAS (descarta los modelos de altavoz y cabeza) y calcula caminos
especulares de orden 0, 1 y 2 con comprobación de que ningún tramo atraviesa otra cara.
"""
import sys
from pathlib import Path
import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / 'herramientas'))
import skp_mfc  # noqa: E402

CS = 343.2   # m/s, 18,2 °C (BRAS)


class Sala:
    def __init__(self, skp, prefijo, area_min=0.0, sin_material=None):
        M = skp_mfc.leer(skp)
        self.caras = []
        for c in skp_mfc.caras(M):
            if sin_material and c['mat'] == '' and c['ruta'] == '':
                c['mat'] = sin_material                  # BRAS cuenta esta cara en ese material
            if not c['mat'].startswith(prefijo):
                continue
            a = skp_mfc.area(c)
            c['area'] = a
            n = c['n']
            c['d'] = float(n @ c['polys'][0][0])
            u = np.cross(n, [0, 0, 1.0])
            if np.linalg.norm(u) < 1e-6:
                u = np.cross(n, [1.0, 0, 0])
            u /= np.linalg.norm(u)
            v = np.cross(n, u)
            c['u'], c['v'] = u, v
            c['p2'] = [np.c_[p @ u, p @ v] for p in c['polys']]
            lo = np.min(np.vstack(c['polys']), 0); hi = np.max(np.vstack(c['polys']), 0)
            c['caja'] = (lo - 1e-6, hi + 1e-6)
            c['reflector'] = a >= area_min
            self.caras.append(c)
        self.N = np.array([c['n'] for c in self.caras])
        self.D = np.array([c['d'] for c in self.caras])
        self.LO = np.array([c['caja'][0] for c in self.caras])
        self.HI = np.array([c['caja'][1] for c in self.caras])

    # ---------- pruebas geométricas ----------
    @staticmethod
    def _en_pol(q, pol):
        x, y = q
        dentro = False
        x1, y1 = pol[:, 0], pol[:, 1]
        x2, y2 = np.roll(x1, -1), np.roll(y1, -1)
        cruza = (y1 > y) != (y2 > y)
        with np.errstate(divide='ignore', invalid='ignore'):
            xi = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
        return bool(np.count_nonzero(cruza & (xi > x)) % 2)

    def en_cara(self, k, p):
        c = self.caras[k]
        q = (p @ c['u'], p @ c['v'])
        if not self._en_pol(q, c['p2'][0]):
            return False
        return not any(self._en_pol(q, h) for h in c['p2'][1:])

    def ocluido(self, a, b, excluir=()):
        """¿Atraviesa el tramo a→b alguna cara (salvo los extremos)?"""
        da = self.N @ a - self.D
        db = self.N @ b - self.D
        cand = np.nonzero((da * db < 0))[0]
        if len(cand) == 0:
            return False
        lo = np.minimum(a, b); hi = np.maximum(a, b)
        cand = cand[np.all(self.LO[cand] <= hi, 1) & np.all(self.HI[cand] >= lo, 1)]
        for k in cand:
            if k in excluir:
                continue
            t = da[k] / (da[k] - db[k])
            if 1e-6 < t < 1 - 1e-6 and self.en_cara(k, a + t * (b - a)):
                return True
        return False

    # ---------- caminos especulares ----------
    def caminos(self, s, r, orden=2):
        out = []
        if not self.ocluido(s, r):
            out.append((0, (), [s, r]))
        lados_s = self.N @ s - self.D
        lados_r = self.N @ r - self.D
        refl = [k for k, c in enumerate(self.caras) if c['reflector']]
        imag1 = {}
        for i in refl:
            if abs(lados_s[i]) < 1e-9:
                continue
            si = s - 2 * lados_s[i] * self.N[i]
            imag1[i] = si
            if lados_s[i] * lados_r[i] > 0:               # fuente y receptor del mismo lado
                t = lados_r[i] / (lados_r[i] - (self.N[i] @ si - self.D[i]))
                q = r + t * (si - r)
                if self.en_cara(i, q) and not self.ocluido(s, q, (i,)) and not self.ocluido(q, r, (i,)):
                    out.append((1, (i,), [s, q, r]))
        if orden >= 2:
            for i, si in imag1.items():
                for j in refl:
                    if j == i:
                        continue
                    lj = self.N[j] @ si - self.D[j]
                    if lj * lados_r[j] <= 0:
                        continue
                    sij = si - 2 * lj * self.N[j]
                    t = lados_r[j] / (lados_r[j] - (self.N[j] @ sij - self.D[j]))
                    q2 = r + t * (sij - r)
                    if not self.en_cara(j, q2):
                        continue
                    a = self.N[i] @ q2 - self.D[i]
                    b = self.N[i] @ si - self.D[i]
                    if a * b >= 0:
                        continue
                    q1 = q2 + a / (a - b) * (si - q2)
                    if not self.en_cara(i, q1):
                        continue
                    if (self.ocluido(s, q1, (i,)) or self.ocluido(q1, q2, (i, j))
                            or self.ocluido(q2, r, (j,))):
                        continue
                    out.append((2, (i, j), [s, q1, q2, r]))
        res = []
        for orden_, caras, pts in out:
            P = np.array(pts)
            L = float(np.sum(np.linalg.norm(np.diff(P, axis=0), axis=1)))
            sal = (P[1] - P[0]) / np.linalg.norm(P[1] - P[0])
            res.append(dict(orden=orden_, caras=caras, L=L, salida=sal,
                            materiales=[self.caras[k]['mat'] for k in caras]))
        return sorted(res, key=lambda c: c['L'])
