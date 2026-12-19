"""Ensayo 39 · V2 · Incidencia oblicua: reacción local frente a extendida con el techo RockFon Sonar G.

BRAS (Aspöck et al., DepositOnce) da la absorción de placas de lana de roca RockFon Sonar G de 20 mm:
a 0° medida en tubo (ISO 10534-2, 100 Hz – 4 kHz) y a 30°, 45° y 60° medida in situ en cámara
semianecoica (≈ 300 Hz – 15 kHz). Fuera de esos intervalos BRAS extrapola.

Prueba D en miniatura: la resistividad se ajusta solo con la medida de 0° (tercios de 125 Hz a 4 kHz)
y con ella se predicen los tres ángulos oblicuos (tercios de 400 Hz a 10 kHz), sin volver a ajustar,
de dos maneras:
  · reacción local: ζ de incidencia normal en R = (ζ cosθ − 1)/(ζ cosθ + 1);
  · reacción extendida: la capa porosa propaga con el número de onda tangencial (lo que hace la
    biblioteca por defecto).
Modelos de capa: Miki y JCA simple, 20 mm sobre fondo rígido.
"""
import json, os, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar

AQUI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(os.environ.get('BIBLIOTECA', AQUI.parent / '2026-12-19-ensayo38-materiales-impedancia'))))
from materiales import modelos as M  # noqa: E402

BRAS = Path(os.environ.get('BRAS_SUPERFICIES', AQUI / 'datos' / 'bras_superficies'))
RES = AQUI / 'resultados'; RES.mkdir(exist_ok=True)
E = 0.020


def leer(ang):
    a = np.loadtxt(BRAS / f'mat_RockFonSonarG_{ang:02d}deg.csv', delimiter=',')
    return a[0], a[1]


fn, a0 = leer(0)
med = {th: leer(th)[1] for th in (30, 45, 60)}


def alfa_banda(capa, fc, theta, local):
    out = []
    for c in fc:
        ff = c * 2 ** (np.linspace(-1 / 6, 1 / 6, 7))
        mat = {'capas': [capa], 'fondo': 'rigido'}
        if theta == 0:
            out.append(M.respuesta(mat, ff)['alfa0'].mean()); continue
        th = np.radians(theta)
        if local:
            z = M.respuesta(mat, ff)['zeta']
            R = (z * np.cos(th) - 1) / (z * np.cos(th) + 1)
        else:
            R = M.reflexion(mat, ff, np.array([th]))[:, 0]
        out.append((1 - np.abs(R) ** 2).mean())
    return np.array(out)


aj = (fn >= 125) & (fn <= 4000)
pr = (fn >= 400) & (fn <= 10000)
res = {}
for nombre, tipo in (('miki', 'poroso_miki'), ('jca_simple', 'poroso_jca_simple')):
    capa = lambda s: {'tipo': tipo, 'espesor': E, 'sigma': s}
    sol = minimize_scalar(lambda ls: float(np.sum((alfa_banda(capa(10 ** ls), fn[aj], 0, True) - a0[aj]) ** 2)),
                          bounds=(3.5, 6.5), method='bounded')
    s = 10 ** sol.x
    e0 = float(np.mean(np.abs(alfa_banda(capa(s), fn[aj], 0, True) - a0[aj])))
    fila = dict(sigma_ajustada=round(float(s)), error_0grados=round(e0, 4))
    for th in (30, 45, 60):
        for local in (True, False):
            mod = alfa_banda(capa(s), fn[pr], th, local)
            fila[f'{th}_{"local" if local else "extendida"}'] = dict(
                error_medio=round(float(np.mean(np.abs(mod - med[th][pr]))), 4),
                sesgo=round(float(np.mean(mod - med[th][pr])), 4))
    fila['media_local'] = round(float(np.mean([fila[f'{t}_local']['error_medio'] for t in (30, 45, 60)])), 4)
    fila['media_extendida'] = round(float(np.mean([fila[f'{t}_extendida']['error_medio'] for t in (30, 45, 60)])), 4)
    res[nombre] = fila
    print(nombre, json.dumps(fila, ensure_ascii=False))
# Referencias: cuánto cambia la medida con el ángulo y qué error da usar α(0°) en todos los ángulos
res['cambio_medido_0_a_60'] = round(float(np.mean(med[60][pr] - a0[pr])), 4)
base = {th: round(float(np.mean(np.abs(a0[pr] - med[th][pr]))), 4) for th in (30, 45, 60)}
res['alfa0_en_todos_los_angulos'] = dict(base, media=round(float(np.mean(list(base.values()))), 4))
print('α(0°) en todos los ángulos:', res['alfa0_en_todos_los_angulos'])
(RES / 'v2_rockfon_angulo.json').write_text(json.dumps(res, indent=1, ensure_ascii=False))
