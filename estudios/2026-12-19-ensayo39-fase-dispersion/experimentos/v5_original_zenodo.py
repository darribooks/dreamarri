"""Ensayo 39 · V5 · ¿Depende V1 de la conversión de G2? Comprobación con el archivo original de Zenodo.

Lee dataset.zip de Gaborit, Jaouen, Dazel y Göransson (doi:10.5281/zenodo.3967083, CC BY 4.0) sin pasar por
ninguna conversión:
  dataset/characterisations/backings/<familia><n>.yaml     → parámetros JCA y espesor de cada probeta
  dataset/characterisations/backings/<familia>.yaml        → media de la familia según los autores
  dataset/measurements/backings/<familia>/<familia><n>.irk → metadatos de la medida (espesor, T, P, cortes)
  dataset/measurements/backings/<familia>/<familia><n>.rok → f, α, R y Zs/Z0
Pasos:
  1. Huella del archivo frente a la publicada en Zenodo.
  2. Coherencia interna: R frente a (Zs/Z0 − 1)/(Zs/Z0 + 1) y α frente a 1 − |R|².
  3. Si está la conversión de G2 (DREAMARRI_PROBETAS), diferencia máxima de R y de parámetros.
  4. Repite V1 con entradas construidas solo desde el original (en una copia temporal de V1, sin tocar sus
     resultados) y compara cada número con resultados/v1_fase_tubo.json.
  5. Tramo 580–620 Hz que V1 excluye: residuo del JCA propio dentro y alrededor del tramo.
  6. Banda que permite el generador hasta el final del archivo (200–4520 Hz): clases A, D y F.
Solo se escriben diferencias y métricas, no los espectros ni los parámetros de terceros.

Uso: GABORIT_ZIP=/ruta/gaborit-3967083.zip [DREAMARRI_PROBETAS=/ruta] python v5_original_zenodo.py
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
import numpy as np

AQUI = Path(__file__).resolve().parents[1]
BIB = Path(os.environ.get('BIBLIOTECA', AQUI.parent / '2026-12-19-ensayo38-materiales-impedancia')).resolve()
sys.path.insert(0, str(BIB))
from materiales import modelos as M  # noqa: E402

ZIP = Path(os.environ['GABORIT_ZIP'])
CONV = Path(os.environ.get('DREAMARRI_PROBETAS', AQUI / 'datos'))
RES = AQUI / 'resultados'; RES.mkdir(exist_ok=True)
MD5_ZENODO = 'a2706f38b7145dcd5b8ed168b935e1fc'      # dataset.zip en zenodo.org/records/3967083
IDS = ['melamine1', 'melamine2', 'melamine3', 'glasswool1', 'glasswool2']
CAMPOS_IRK = ['fecha', 'id', 'espesor', 'plenum', 'l', 's', 'fs', 'radio', 'prom1', 'prom2',
              'T', 'P', 'humedad', 'corte_alto', 'corte_bajo', 'pos_mic_cavidad']
F_V1 = 200 + 4 * np.arange(951.0)


def yaml_plano(texto):
    out = {}
    for linea in texto.splitlines():
        if ':' in linea and not linea.lstrip().startswith('#'):
            k, v = [t.strip() for t in linea.split(':', 1)]
            try:
                out[k] = float(v)
            except ValueError:
                out[k] = v
    return out


def numero(v):
    try:
        return float(v)
    except ValueError:
        return v


# 1. Huella --------------------------------------------------------------------------------------------
crudo = ZIP.read_bytes()
huella = dict(md5=hashlib.md5(crudo).hexdigest(), sha256=hashlib.sha256(crudo).hexdigest(), bytes=len(crudo),
              md5_publicado_zenodo=MD5_ZENODO)
huella['coincide'] = huella['md5'] == MD5_ZENODO
print('archivo', huella)

# Lectura del original ----------------------------------------------------------------------------------
orig, medias_autores = {}, {}
with zipfile.ZipFile(ZIP) as z:
    nombres = set(z.namelist())
    raiz = 'dataset/'
    for fam in ('melamine', 'glasswool'):
        medias_autores[fam] = yaml_plano(z.read(f'{raiz}characterisations/backings/{fam}.yaml').decode('utf-8-sig'))
    for pid in IDS:
        fam = pid[:-1]
        par = yaml_plano(z.read(f'{raiz}characterisations/backings/{pid}.yaml').decode('utf-8-sig'))
        base = f'{raiz}measurements/backings/{fam}/{pid}'
        irk_l = z.read(base + '.irk').decode('utf-8-sig').splitlines()
        irk = {k: numero(v.strip()) for k, v in zip(CAMPOS_IRK, irk_l)}
        filas = z.read(base + '.rok').decode('utf-8-sig').splitlines()
        assert filas[0].startswith('#') and filas[0].split('\t')[2].strip() == 'R(Re)'
        tab = np.array([[float(t) for t in r.split('\t')[:6]] for r in filas[1:] if r.strip()])
        f, alfa, rr, ri, zr, zi = tab.T
        orig[pid] = dict(par=par, irk=irk, f=f, alfa=alfa, R=rr + 1j * ri, Z=zr + 1j * zi)

# 2. Coherencia interna ---------------------------------------------------------------------------------
coherencia = {}
for pid, o in orig.items():
    coherencia[pid] = dict(filas=int(len(o['f'])), f_min=float(o['f'][0]), f_max=float(o['f'][-1]),
                           paso_hz=float(np.unique(np.round(np.diff(o['f']), 6))[0]),
                           R_frente_Zs=float(np.max(np.abs(o['R'] - (o['Z'] - 1) / (o['Z'] + 1)))),
                           alfa_frente_R=float(np.max(np.abs(o['alfa'] - (1 - np.abs(o['R']) ** 2)))))
meta = {k: sorted({str(orig[p]['irk'][k]) for p in IDS}) for k in ('T', 'P', 'humedad', 'corte_bajo', 'corte_alto', 'plenum', 'radio')}
print('coherencia', coherencia)
print('metadatos comunes', meta)

# Espesor: la caracterización (yaml) frente al registro de la medida (irk)
espesores = {pid: dict(yaml=orig[pid]['par'].get('thickness'), irk=orig[pid]['irk']['espesor']) for pid in IDS}

# 3. Conversión de G2 frente al original ----------------------------------------------------------------


def leer_js(ruta, nombre):
    s = Path(ruta).read_text()
    i = s.index('{', s.index(nombre) + len(nombre))
    prof = 0
    for j in range(i, len(s)):
        prof += s[j] == '{'
        prof -= s[j] == '}'
        if prof == 0:
            break
    return json.loads(s[i:j + 1])


CLAVE_G2 = dict(sigma=('sigma', 1), phi=('phi', 1), tortuosity=('alpha', 1), viscous=('Lambda', 1e-6),
                thermal=('Lambda_prime', 1e-6))
conversion = None
if (CONV / 'probetas.js').exists() and (CONV / 'porousData.js').exists():
    tubos = leer_js(CONV / 'probetas.js', 'export const tubes =')
    paneles = leer_js(CONV / 'porousData.js', 'export const panels = Object.freeze(')
    conversion = {}
    for pid in IDS:
        o = orig[pid]
        k = (o['f'] >= 200) & (o['f'] <= 4000)
        Rg = np.array([complex(a, b) for a, b in tubos[pid]])
        dif = {g: abs(paneles[pid][g] - o['par'][y] * esc) / abs(o['par'][y] * esc) for g, (y, esc) in CLAVE_G2.items()}
        conversion[pid] = dict(mismas_frecuencias=bool(np.allclose(o['f'][k], F_V1)),
                               R_dif_max=float(np.max(np.abs(Rg - o['R'][k]))),
                               R_conjugado=bool(np.max(np.abs(Rg - np.conj(o['R'][k]))) < np.max(np.abs(Rg - o['R'][k]))),
                               parametros_dif_rel_max=float(max(dif.values())),
                               espesor_g2_igual_a=('yaml' if np.isclose(paneles[pid]['depth'], espesores[pid]['yaml'])
                                                   else 'irk' if np.isclose(paneles[pid]['depth'], espesores[pid]['irk'])
                                                   else 'ninguno'))
    print('conversión de G2 frente al original', conversion)
else:
    print('sin la conversión de G2 en', CONV, ': se omite el paso 3')

# 4. V1 repetido solo con el original --------------------------------------------------------------------
tmp = Path(tempfile.mkdtemp(prefix='e39v5_'))
try:
    (tmp / 'experimentos').mkdir(); (tmp / 'datos').mkdir()
    shutil.copy(AQUI / 'experimentos' / 'v1_fase_tubo.py', tmp / 'experimentos' / 'v1_fase_tubo.py')
    tubos_o, paneles_o = {}, {}
    for pid in IDS:
        o = orig[pid]
        k = (o['f'] >= 200) & (o['f'] <= 4000)
        assert np.allclose(o['f'][k], F_V1)
        tubos_o[pid] = [[float(r.real), float(r.imag)] for r in o['R'][k]]
        p = o['par']
        paneles_o[pid] = dict(depth=espesores[pid]['yaml'], sigma=p['sigma'], phi=p['phi'], tortuosity=p['alpha'],
                              viscous=p['Lambda'] * 1e-6, thermal=p['Lambda_prime'] * 1e-6)
    (tmp / 'datos' / 'probetas.js').write_text('export const tubes = ' + json.dumps(tubos_o) + ';\n')
    (tmp / 'datos' / 'porousData.js').write_text('export const panels = Object.freeze(' + json.dumps(paneles_o) + ');\n')
    env = dict(os.environ, DREAMARRI_PROBETAS=str(tmp / 'datos'), BIBLIOTECA=str(BIB))
    salida = subprocess.run([sys.executable, str(tmp / 'experimentos' / 'v1_fase_tubo.py')], env=env, cwd=tmp,
                            capture_output=True, text=True)
    if salida.returncode:
        raise RuntimeError('V1 con el original falló:\n' + salida.stderr[-2000:])
    nuevo = json.loads((tmp / 'resultados' / 'v1_fase_tubo.json').read_text())
finally:
    shutil.rmtree(tmp, ignore_errors=True)
previo = json.loads((RES / 'v1_fase_tubo.json').read_text())


def comparar(a, b, ruta=''):
    """Devuelve (números comparados, diferencia absoluta máxima, rutas distintas que no son números)."""
    if isinstance(a, dict) and isinstance(b, dict):
        n, d, otras = 0, 0.0, []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                otras.append(ruta + '/' + k); continue
            n2, d2, o2 = comparar(a[k], b[k], ruta + '/' + k)
            n, d, otras = n + n2, max(d, d2), otras + o2
        return n, d, otras
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return 1, abs(a - b), []
    return 0, 0.0, ([] if a == b else [ruta])


n_cmp, d_max, distintas = comparar(nuevo, previo)
repeticion_v1 = dict(numeros_comparados=n_cmp, dif_abs_max=d_max, campos_distintos=distintas,
                     convencion_original=nuevo['convencion_datos'], identico=(d_max == 0 and not distintas),
                     resumen_original={c: v['fase_grados'] for c, v in nuevo['resumen'].items()})
print('V1 con el original:', repeticion_v1)

# Medias de los autores frente a la media de las probetas que usa la biblioteca
medias = {}
for fam in ('melamine', 'glasswool'):
    ps = [orig[p]['par'] for p in IDS if p.startswith(fam)]
    medias[fam] = {k: round(float(abs(medias_autores[fam][k] / np.mean([q[k] for q in ps]) - 1)), 4)
                   for k in ('sigma', 'phi', 'alpha', 'Lambda', 'Lambda_prime', 'thickness')}
print('media de los autores frente a la media de las probetas (diferencia relativa)', medias)

# 5 y 6. Tramo excluido y banda completa ----------------------------------------------------------------
AIRE = M.aire(T=23.0, P0=100900.0)


def modelo(pid, tipo, f):
    p, d = orig[pid]['par'], espesores[pid]['yaml']
    if tipo == 'A':
        capa = dict(tipo='poroso_jca', espesor=d, sigma=p['sigma'], phi=p['phi'], alfa_inf=p['alpha'],
                    Lambda=p['Lambda'] * 1e-6, Lambda_p=p['Lambda_prime'] * 1e-6)
    else:
        capa = dict(tipo='poroso_jca_simple', espesor=d, sigma=p['sigma'])
    return M.respuesta({'capas': [capa], 'fondo': 'rigido'}, f, AIRE)['R0']


def fase_err(Rm, Rx):
    return np.abs(np.angle(Rm * np.conj(Rx), deg=True))


tramo = {}
for pid in IDS:
    o = orig[pid]
    k = (o['f'] >= 500) & (o['f'] <= 700)
    f, Rx = o['f'][k], o['R'][k]
    e = fase_err(modelo(pid, 'A', f), Rx)
    v = np.abs(modelo(pid, 'A', f) - Rx)
    dentro, antes, despues = (f >= 580) & (f <= 620), f < 580, f > 620
    # rugosidad de la medida: |segunda diferencia de R| (no depende de ningún modelo)
    rug = np.r_[np.nan, np.abs(np.diff(Rx, 2)), np.nan]
    tramo[pid] = dict(fase_dentro=round(float(e[dentro].mean()), 2), fase_fuera=round(float(e[antes | despues].mean()), 2),
                      vector_dentro=round(float(v[dentro].mean()), 4), vector_fuera=round(float(v[antes | despues].mean()), 4),
                      rugosidad_dentro=round(float(np.nanmean(rug[dentro])), 5),
                      rugosidad_fuera=round(float(np.nanmean(rug[antes | despues])), 5))
print('tramo 580–620 Hz', tramo)

banda = {}
for nombre, tope, excluir in (('200_4000_Hz_sin_580_620', 4000, True), ('200_4000_Hz_con_580_620', 4000, False),
                              ('200_4520_Hz_sin_580_620', 4520, True)):
    filas = {c: [] for c in ('A_jca_propio', 'D_jca_simple_sigma', 'F_admitancia_real')}
    for pid in IDS:
        o = orig[pid]
        k = (o['f'] >= 200) & (o['f'] <= tope)
        if excluir:
            k &= ~((o['f'] >= 580) & (o['f'] <= 620))
        f, Rx = o['f'][k], o['R'][k]
        # mismo redondeo que V1: por probeta a 0,01° y luego la media
        filas['A_jca_propio'].append(round(float(fase_err(modelo(pid, 'A', f), Rx).mean()), 2))
        filas['D_jca_simple_sigma'].append(round(float(fase_err(modelo(pid, 'D', f), Rx).mean()), 2))
        filas['F_admitancia_real'].append(round(float(fase_err(np.abs(Rx) + 0j, Rx).mean()), 2))
    banda[nombre] = {c: round(float(np.mean(v)), 2) for c, v in filas.items()}
print('banda', banda)

(RES / 'v5_original_zenodo.json').write_text(json.dumps(dict(
    fuente='Gaborit, Jaouen, Dazel y Göransson, doi:10.5281/zenodo.3967083 (CC BY 4.0), dataset.zip original',
    huella=huella, coherencia_interna=coherencia, metadatos_comunes=meta,
    espesor_yaml_igual_irk={p: bool(np.isclose(v['yaml'], v['irk'])) for p, v in espesores.items()},
    conversion_g2=conversion, repeticion_v1=repeticion_v1,
    media_autores_frente_media_probetas_dif_rel=medias, tramo_580_620=tramo, banda_completa=banda),
    indent=1, ensure_ascii=False))
print('escrito', RES / 'v5_original_zenodo.json')
