"""E2b · ¿Coinciden las polares del catálogo (polar-cache, horizontal y vertical, solo nivel) con
la medición completa del 8030C de Jade? Diferencia de nivel relativo al eje por ángulo y tercio."""
import sys, json, base64
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import *
OUT = Path(__file__).resolve().parents[1] / 'resultados'

def traza(t, k):
    v = t[k]
    if isinstance(v, dict):
        return np.frombuffer(base64.b64decode(v['bdata']), dtype=np.dtype(v['dtype']).newbyteorder('<'))
    return np.array(v, float)

def carga_catalogo(nombre):
    d = json.loads((DATOS / 'polar-cache' / nombre).read_text())
    out = {}
    for t in d['data']:
        a = '0' if t['name'] == 'ON' else t['name'].replace('°', '').strip()
        try:
            ang = float(a)
        except ValueError:
            continue
        out[ang] = (traza(t, 'x'), traza(t, 'y'))
    return out

def tercio(f, spl, c):
    m = (f >= c / 2 ** (1 / 6)) & (f <= c * 2 ** (1 / 6))
    return 10 * np.log10(np.mean(10 ** (spl[m] / 10)))

A, E, Hf, _ = carga_8030c(corregir=True)
f = np.fft.rfftfreq(NFFT, 1 / FS)
def jade(plano, ang):
    a = int(round(ang / 5))
    if plano == 'Horizontal':
        h = Hf[a % 72, 18]
    else:                                     # vertical: + hacia arriba
        if abs(a) <= 18:
            h = Hf[0, 18 + a]
        else:
            h = Hf[36, 18 + (36 - a if a > 0 else -36 - a)]
    return db(h)

res = {}
for plano in ['Horizontal', 'Vertical']:
    cat = carga_catalogo(f'Genelec 8030C {plano}.json')
    ref_f, ref_y = cat[0.0]
    filas = []
    for ang in sorted(cat):
        if ang % 10 or abs(ang) > 90:
            continue
        fc, yc = cat[ang]
        jd = jade(plano, ang)
        fila = []
        for c in TERCIOS:
            cat_rel = tercio(fc, yc, c) - tercio(ref_f, ref_y, c)
            m = (f >= c / 2 ** (1 / 6)) & (f <= c * 2 ** (1 / 6))
            jade_rel = 10 * np.log10(np.mean(10 ** (jd[m] / 10)))
            fila.append(cat_rel - jade_rel)
        filas.append((ang, fila))
    D = np.array([r for _, r in filas])
    res[plano] = dict(angulos=[a for a, _ in filas], frecuencias=TERCIOS.tolist(),
                      diferencia_db=np.round(D, 2).tolist(),
                      media_abs_por_tercio=np.round(abs(D).mean(0), 2).tolist(),
                      media_abs=round(float(abs(D).mean()), 2))
    print(plano, 'diferencia media |catálogo − Jade| =', res[plano]['media_abs'], 'dB; por tercio:',
          dict(zip(TERCIOS.astype(int).tolist()[::3], res[plano]['media_abs_por_tercio'][::3])))
(OUT / 'e2b_catalogo_vs_medida.json').write_text(json.dumps(res, indent=1))
