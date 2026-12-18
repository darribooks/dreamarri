"""Ensayo 36 · B · Resumen de la prueba de orientaciones en CR1 y CR4.

Agrupa las ventanas por lo lejos que sale el camino de los meridianos H/V del altavoz
(distancia angular a los planos vertical y horizontal que contienen el eje: 0° sobre un
meridiano, 35,3° como máximo en la diagonal) y por lo dominante que es el camino en su
ventana (aislamiento: parte de la energía prevista entre 1 y 8 kHz que es de ese camino).
"""
import json
from pathlib import Path
import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
OUT = RAIZ / 'resultados'
MODELOS = ['omni', 'motor_niveles', 'meridianos_complejo', 'medida', 'repeticion']
AISL = float(__import__('sys').argv[1]) if len(__import__('sys').argv) > 1 else 0.9
REP_MAX = 0.5          # CR1: la ventana debe repetirse con la puerta en otro ángulo (dB RMS por banda)


def dist_meridiano(T, P):
    t, p = np.radians(T), np.radians(P)
    y, z = np.sin(t) * np.sin(p), np.sin(t) * np.cos(p)
    return np.degrees(np.minimum(np.arcsin(np.minimum(abs(y), 1)), np.arcsin(np.minimum(abs(z), 1))))


def grupo(c):
    d = float(np.max(dist_meridiano(np.array(c['T']), np.array(c['P']))))
    c['dist_meridiano_max'] = round(d, 1)
    if c['aislamiento'] < AISL:
        return None
    rep = c['niveles_rms_db'].get('repeticion')
    if rep and max(rep.values()) > REP_MAX:
        return None
    if d < 5:
        return 'en_meridianos'
    if d >= 10:
        return 'fuera_de_meridianos'
    return None


res = {'criterio': dict(aislamiento_min=AISL, repeticion_max_db=REP_MAX, en_meridianos='distancia < 5° en las 4 orientaciones',
                        fuera='distancia ≥ 10° en alguna orientación'), 'salas': {}}
for sala in ['CR1', 'CR4']:
    p = OUT / ('a_orientaciones_%s.json' % sala)
    if not p.exists():
        continue
    J = json.loads(p.read_text())
    bandas = J['bandas']
    G = {}
    for c in J['casos']:
        g = grupo(c)
        if g:
            G.setdefault(g, []).append(c)
    out = {}
    for g, cs in G.items():
        r = {'n': len(cs), 'ventanas': [dict(emisor=c['emisor'], receptor=c['receptor'], superficies=c['superficies'],
                                             retraso_ms=c['retraso_ms'], dist_meridiano_max=c['dist_meridiano_max'],
                                             aislamiento=c['aislamiento']) for c in cs]}
        for m in MODELOS:
            vals = [c['niveles_rms_db'][m] for c in cs if m in c['niveles_rms_db']]
            if vals:
                r.setdefault('niveles_rms_db', {})[m] = {b: round(float(np.mean([v[b] for v in vals])), 2) for b in bandas}
                r.setdefault('n_por_modelo', {})[m] = len(vals)
            if m == 'repeticion':
                vals = [c['repeticion'] for c in cs if 'repeticion' in c]
            else:
                vals = [c['metodos'][m] for c in cs if m in c['metodos']]
            if vals:
                r.setdefault('residuo_complejo_db', {})[m] = {b: round(float(np.mean([v[b]['residuo_db'] for v in vals])), 2) for b in bandas}
        # dispersión entre ventanas del error de niveles (desviación típica) para valorar diferencias
        for m in ('omni', 'motor_niveles', 'meridianos_complejo'):
            vals = [c['niveles_rms_db'][m] for c in cs]
            r.setdefault('niveles_dt_db', {})[m] = {b: round(float(np.std([v[b] for v in vals])), 2) for b in bandas}
        out[g] = r
    res['salas'][sala] = out

(OUT / ('b_resumen_aislamiento%.1f.json' % AISL)).write_text(json.dumps(res, indent=1, ensure_ascii=False))
for sala, gs in res['salas'].items():
    for g, r in gs.items():
        print(sala, g, 'n =', r['n'])
        for m, v in r['niveles_rms_db'].items():
            print('   niveles', m.ljust(20), v)
        for m, v in r['residuo_complejo_db'].items():
            print('   complejo', m.ljust(19), v)
