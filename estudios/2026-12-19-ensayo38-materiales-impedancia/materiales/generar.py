"""Resuelve el catálogo (ajustes incluidos) y escribe las tablas de la biblioteca.

Salidas en la carpeta indicada:
  materiales_acusticos.json  — todo: construcción numérica, ajuste, validación y tablas por tercio
  materiales_tercios.csv     — una fila por material y tercio de octava (20 Hz – 20 kHz)
  validacion.csv             — α publicada frente a α del modelo por octava (125 Hz – 4 kHz)
"""
import csv, json, sys
from pathlib import Path
import numpy as np
from . import modelos as M
from . import ajuste as AJ
from .catalogo import MATERIALES, FUENTES, CLASES_FASE, CLASE_FASE_SIN_FASE

VERSION = '1.1.0'


def resolver_todo(guardados=None):
    out = []
    for mat in MATERIALES:
        if 'ideal' in mat:
            out.append((dict(mat, capas=[], fondo='rigido'), None)); continue
        m, inf = AJ.ajustar(mat, guardados=guardados)
        out.append((m, inf))
    return out


def tabla(m):
    fc, nom = M.tercios()
    r = M.respuesta(m, fc)
    a0b, aeb = M.media_banda(m, fc, 1 / 3)
    return dict(f_nominal=nom, f_centro=np.round(fc, 9).tolist(),
                zeta_re=np.round(r['zeta'].real, 6).tolist(), zeta_im=np.round(r['zeta'].imag, 6).tolist(),
                R0_modulo=np.round(np.abs(r['R0']), 6).tolist(), R0_fase_grados=np.round(np.degrees(np.angle(r['R0'])), 4).tolist(),
                alfa0=np.round(r['alfa0'], 6).tolist(), alfa_est=np.round(r['alfa_est'], 6).tolist(),
                alfa0_banda=np.round(a0b, 6).tolist(), alfa_est_banda=np.round(aeb, 6).tolist(),
                dispersion=np.round(M.dispersion(fc, m.get('profundidad', 0.0)), 4).tolist()), nom


def comprobar(m):
    """Pasividad en una rejilla densa: Re ζ ≥ 0 y |R(θ)| ≤ 1."""
    if 'ideal' in m:
        return dict(re_zeta_min=1.0, R_max=1.0, pasivo=True)
    ff = np.geomspace(10, 20000, 300)
    r = M.respuesta(m, ff)
    Rth = M.reflexion(m, ff, M.THETA_GL)
    return dict(re_zeta_min=float(r['zeta'].real.min()), R_max=float(np.abs(Rth).max()),
                pasivo=bool(r['zeta'].real.min() >= -1e-9 and np.abs(Rth).max() <= 1 + 1e-9))


def generar(carpeta, publico=True, guardados=None):
    """publico=True deja fuera los valores publicados de terceros (solo errores del contraste)."""
    carpeta = Path(carpeta); carpeta.mkdir(parents=True, exist_ok=True)
    if guardados is None and (carpeta / 'parametros_ajustados.json').exists():
        guardados = json.loads((carpeta / 'parametros_ajustados.json').read_text())
    salida, filas_t, filas_v, nuevos = [], [], [], {}
    for m, inf in resolver_todo(guardados):
        if inf:
            nuevos[m['id']] = {k: inf[k] for k in ('parametros', 'error_medio', 'error_max', 'en_limite') if k in inf}
        t, nom = tabla(m)
        oct_est = M.octavas_desde_tercios(t['alfa_est_banda'], nom)
        oct_0 = M.octavas_desde_tercios(t['alfa0_banda'], nom)
        val = None
        if not inf and not m.get('alfa_publicada') and guardados and guardados.get(m['id'], {}).get('prediccion'):
            g_ = guardados[m['id']]
            val = dict(octavas=AJ.OCT, alfa_modelo=np.round(AJ.alfa_octavas(m), 4).tolist(), error_medio=g_['error_medio'],
                       error_max=g_['error_max'], ajustado=False, fuente=m.get('fuente_alfa'))
        elif inf and inf.get('guardado'):
            val = dict(octavas=AJ.OCT, alfa_modelo=np.round(AJ.alfa_octavas(m), 4).tolist(),
                       error_medio=round(inf['error_medio'], 4), error_max=round(inf['error_max'], 4),
                       ajustado=True, fuente=m.get('fuente_alfa'))
        elif m.get('alfa_publicada'):
            mod = AJ.alfa_octavas(m) if 'ideal' not in m else np.zeros(6)
            pub = np.array([m['alfa_publicada'][o] for o in AJ.OCT])
            val = dict(octavas=AJ.OCT, alfa_publicada=pub.tolist(), alfa_modelo=np.round(mod, 4).tolist(),
                       error_medio=round(float(np.mean(np.abs(mod - np.minimum(pub, 1)))), 4),
                       error_max=round(float(np.max(np.abs(mod - np.minimum(pub, 1)))), 4),
                       ajustado=bool(inf), fuente=m.get('fuente_alfa'))
            if not inf:
                nuevos[m['id']] = dict(prediccion=True, parametros={}, error_medio=val['error_medio'], error_max=val['error_max'])
            if publico:
                val.pop('alfa_publicada')
            for o, p_, q in zip(AJ.OCT, pub, mod):
                filas_v.append([m['id'], o, p_, round(float(q), 4), round(float(q - min(p_, 1)), 4), 'ajuste' if inf else 'prediccion'])
        chk = comprobar(m)
        e = dict(id=m['id'], nombre=m['nombre'], grupo=m['grupo'], aplicacion=m['aplicacion'],
                 confianza=m['confianza'], fuentes=m.get('fuentes', []), nota=m.get('nota', ''),
                 ideal=m.get('ideal'), construccion=dict(capas=m.get('capas', []), fondo=m.get('fondo', 'rigido'), paralelo=m.get('paralelo', [])),
                 parametros_ajustados=(inf or {}).get('parametros'), parametros_en_limite=(inf or {}).get('en_limite'),
                 validacion=val, pasividad=chk,
                 profundidad=m.get('profundidad'), origen_profundidad=m.get('origen_profundidad'),
                 clase_fase=m.get('clase_fase'), incertidumbre_fase_grados=CLASES_FASE[m['clase_fase']]['grados'],
                 octavas=dict(f=M.OCTAVAS, alfa_est=[round(oct_est[o], 4) for o in M.OCTAVAS],
                              alfa0=[round(oct_0[o], 4) for o in M.OCTAVAS],
                              dispersion=[round(float(x), 4) for x in M.dispersion(np.array(M.OCTAVAS, float), m.get('profundidad', 0.0))]),
                 tercios=t)
        salida.append(e)
        for i, f in enumerate(nom):
            filas_t.append([m['id'], f, t['f_centro'][i], t['zeta_re'][i], t['zeta_im'][i], t['R0_modulo'][i],
                            t['R0_fase_grados'][i], t['alfa0'][i], t['alfa_est'][i], t['alfa0_banda'][i], t['alfa_est_banda'][i]])
    doc = dict(version=VERSION, convencion='e^{+jωt}; ζ = Zs/(ρ0·c0), incidencia normal; R = (ζ·cosθ − 1)/(ζ·cosθ + 1) con reacción local',
               aire={k: (float(v) if not isinstance(v, str) else v) for k, v in M.AIRE.items()},
               bandas='tercios de octava ISO 266 (base 10), 20 Hz – 20 kHz; ζ, R0, α0 y α_est en la frecuencia central; '
                      '*_banda = media de 7 puntos en el tercio',
               dispersion='s = mín(0,99; máx(0,05; 0,5·√(h·f/343))) con h = profundidad característica (regla de BRAS, ensayo 39)',
               clases_fase=CLASES_FASE, fase_sin_modelo_grados=CLASE_FASE_SIN_FASE,
               fuentes=FUENTES, materiales=salida)
    (carpeta / 'materiales_acusticos.json').write_text(json.dumps(doc, ensure_ascii=False, indent=1))
    (carpeta / 'materialesAcusticos.datos.js').write_text(
        '// Generado por materiales/generar.py — no editar a mano.\n'
        '// Tablas por tercio de octava, construcción numérica, ajuste y validación de cada material.\n'
        'export const DATOS = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n')
    with open(carpeta / 'materiales_tercios.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['id', 'f_nominal_hz', 'f_centro_hz', 'zeta_re', 'zeta_im', 'R0_modulo', 'R0_fase_grados',
                    'alfa0', 'alfa_est', 'alfa0_banda', 'alfa_est_banda'])
        w.writerows(filas_t)
    if nuevos and any(m_.get('alfa_publicada') for m_ in MATERIALES):      # solo tras un ajuste con datos
        (carpeta / 'parametros_ajustados.json').write_text(json.dumps(nuevos, ensure_ascii=False, indent=1))
    if not publico and filas_v:
        with open(carpeta / 'validacion.csv', 'w', newline='') as fh:
            w = csv.writer(fh)
            w.writerow(['id', 'octava_hz', 'alfa_publicada', 'alfa_modelo', 'diferencia', 'tipo'])
            w.writerows(filas_v)
    return doc
