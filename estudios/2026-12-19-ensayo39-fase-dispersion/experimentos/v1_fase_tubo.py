"""Ensayo 39 · V1 · ¿Cuánto se equivoca la fase de cada clase de modelo de la biblioteca?

Datos: coeficiente de reflexión complejo medido en tubo de impedancia (tres micrófonos, 44,44 mm) de
tres probetas de melamina y dos de lana de vidrio con fondo rígido, 200–4000 Hz cada 4 Hz
(Gaborit, Jaouen, Dazel y Göransson, doi:10.5281/zenodo.3967083, CC BY 4.0), con sus parámetros JCA
caracterizados. Se excluye 580–620 Hz por un problema instrumental documentado. Aire de la medida:
23 °C y 100,9 kPa.

Modelos, de más a menos información (las mismas clases que usa la biblioteca):
  A. JCA con los parámetros caracterizados de la propia probeta (techo alcanzable).
  A2. JCA con la media de las otras probetas de la misma familia (dejando fuera la evaluada).
  B. Biblioteca, melamina JCA de otra fuente (Kino y Ueno vía Ballesteros et al.) con el espesor de la
     probeta: confianza «alta» aplicada a otra muestra del mismo material.
  C. Solo σ de la probeta: Miki (clase «media», como las lanas de fabricante).
  D. Solo σ de la probeta: JCA simple (σ, φ = 0,95), la capa pasiva de la biblioteca.
  E. Solo la absorción por tercios (250 Hz – 4 kHz): σ de JCA simple ajustada al módulo con el espesor
     conocido (clase «baja», como los materiales ajustados a tablas).
  F. Admitancia real deducida de α en cada frecuencia (fase nula del factor de reflexión): lo que hace
     G2 hoy en superficies sin parámetros.
Métricas: error angular medio |∠(R_modelo/R_medido)|, error medio de |R| en dB y |R_modelo − R_medido|.
"""
import json, os, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar

AQUI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(os.environ.get('BIBLIOTECA', AQUI.parent / '2026-12-19-ensayo38-materiales-impedancia'))))
from materiales import modelos as M  # noqa: E402

DATOS = Path(os.environ.get('DREAMARRI_PROBETAS', AQUI / 'datos'))
RES = AQUI / 'resultados'; RES.mkdir(exist_ok=True)


def leer_js(ruta, nombre):
    s = Path(ruta).read_text()
    i = s.index(nombre) + len(nombre)
    i = s.index('{', i)
    prof, j = 0, i
    for j in range(i, len(s)):
        prof += s[j] == '{'
        prof -= s[j] == '}'
        if prof == 0:
            break
    return json.loads(s[i:j + 1])


tubos = leer_js(DATOS / 'probetas.js', 'export const tubes =')
paneles = leer_js(DATOS / 'porousData.js', 'export const panels = Object.freeze(')
IDS = ['melamine1', 'melamine2', 'melamine3', 'glasswool1', 'glasswool2']
AIRE = M.aire(T=23.0, P0=100900.0)
f = 200 + 4 * np.arange(951.0)
ok = ~((f >= 580) & (f <= 620))
MEL_BIB = dict(sigma=10500, phi=0.995, alfa_inf=1.0059, Lambda=240e-6, Lambda_p=470e-6)


def R_de(capas):
    return M.respuesta({'capas': capas, 'fondo': 'rigido'}, f, AIRE)['R0']


def metricas(Rm, Rx):
    k = ok
    fase = np.abs(np.angle(Rm[k] * np.conj(Rx[k]), deg=True))
    nivel = np.abs(20 * np.log10(np.abs(Rm[k]) / np.abs(Rx[k])))
    return dict(fase_grados=round(float(fase.mean()), 2), fase_p90=round(float(np.percentile(fase, 90)), 2),
                nivel_db=round(float(nivel.mean()), 3), vector=round(float(np.abs(Rm[k] - Rx[k]).mean()), 4))


def tercios_alfa(alfa):
    fc = 1000 * 10 ** (np.arange(-6, 7) / 10)          # 250 Hz – 4 kHz
    out = []
    for c in fc:
        b = ok & (f >= c * 2 ** (-1 / 6)) & (f < c * 2 ** (1 / 6))
        out.append(alfa[b].mean())
    return fc, np.array(out)


res = {}
convencion = None
for pid in IDS:
    p = paneles[pid]
    Rx = np.array([complex(a, b) for a, b in tubos[pid]])
    d = p['depth']
    propio = dict(tipo='poroso_jca', espesor=d, sigma=p['sigma'], phi=p['phi'], alfa_inf=p['tortuosity'],
                  Lambda=p['viscous'], Lambda_p=p['thermal'])
    RA = R_de([propio])
    if convencion is None:                              # decide la convención con el modelo propio
        e_tal = metricas(RA, Rx)['fase_grados']; e_conj = metricas(RA, np.conj(Rx))['fase_grados']
        convencion = 'tal cual' if e_tal <= e_conj else 'conjugada'
        print('convención de los datos:', convencion, '(error JCA propio', e_tal, 'frente a', e_conj, ')')
    if convencion == 'conjugada':
        Rx = np.conj(Rx)
    fila = {'espesor_m': d, 'sigma': p['sigma']}
    fila['A_jca_propio'] = metricas(RA, Rx)
    fam = [q for q in IDS if q[:-1] == pid[:-1] and q != pid]
    media = {k: float(np.mean([paneles[q][k] for q in fam])) for k in ('sigma', 'phi', 'tortuosity', 'viscous', 'thermal')}
    fila['A2_jca_familia'] = metricas(R_de([dict(tipo='poroso_jca', espesor=d, sigma=media['sigma'], phi=media['phi'],
                                                 alfa_inf=media['tortuosity'], Lambda=media['viscous'], Lambda_p=media['thermal'])]), Rx)
    if pid.startswith('melamine'):
        fila['B_biblioteca_melamina'] = metricas(R_de([dict(tipo='poroso_jca', espesor=d, **MEL_BIB)]), Rx)
    fila['C_miki_sigma'] = metricas(R_de([dict(tipo='poroso_miki', espesor=d, sigma=p['sigma'])]), Rx)
    fila['D_jca_simple_sigma'] = metricas(R_de([dict(tipo='poroso_jca_simple', espesor=d, sigma=p['sigma'])]), Rx)
    # E: ajuste a la absorción por tercios
    fc, obj = tercios_alfa(1 - np.abs(Rx) ** 2)
    def coste(ls):
        r = M.respuesta({'capas': [dict(tipo='poroso_jca_simple', espesor=d, sigma=10 ** ls)], 'fondo': 'rigido'}, f, AIRE)
        _, a = tercios_alfa(r['alfa0'])
        return float(np.sum((a - obj) ** 2))
    sol = minimize_scalar(coste, bounds=(3, 6.5), method='bounded')
    sE = 10 ** sol.x
    fila['E_ajuste_a_alfa'] = dict(metricas(R_de([dict(tipo='poroso_jca_simple', espesor=d, sigma=sE)]), Rx), sigma_ajustada=round(float(sE)))
    # F: admitancia real desde α (fase nula de R)
    fila['F_admitancia_real'] = metricas(np.abs(Rx) + 0j, Rx)
    res[pid] = fila
    print(pid, {k: (v['fase_grados'], v['nivel_db']) for k, v in fila.items() if isinstance(v, dict)})

clases = ['A_jca_propio', 'A2_jca_familia', 'B_biblioteca_melamina', 'C_miki_sigma', 'D_jca_simple_sigma', 'E_ajuste_a_alfa', 'F_admitancia_real']
resumen = {}
for c in clases:
    v = [res[p][c] for p in IDS if c in res[p]]
    resumen[c] = dict(probetas=len(v), fase_grados=round(float(np.mean([x['fase_grados'] for x in v])), 2),
                      fase_max_probeta=round(float(np.max([x['fase_grados'] for x in v])), 2),
                      nivel_db=round(float(np.mean([x['nivel_db'] for x in v])), 3),
                      vector=round(float(np.mean([x['vector'] for x in v])), 4))
print(json.dumps(resumen, indent=1, ensure_ascii=False))
familias = {fam: {k: round(float(np.mean([paneles[q][k] for q in IDS if q.startswith(fam)])), 9)
                  for k in ('depth', 'sigma', 'phi', 'tortuosity', 'viscous', 'thermal')} for fam in ('melamine', 'glasswool')}
print('medias por familia', familias)
(RES / 'v1_fase_tubo.json').write_text(json.dumps(dict(convencion_datos=convencion, aire=dict(T=23.0, P0=100900.0),
                                                       frecuencias='200–4000 Hz cada 4 Hz, sin 580–620 Hz',
                                                       probetas=res, resumen=resumen, medias_familia=familias), indent=1, ensure_ascii=False))
