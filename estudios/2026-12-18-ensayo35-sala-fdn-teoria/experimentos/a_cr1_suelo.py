"""Ensayo 35 · A · Reflexión del suelo fuera de los meridianos en una sala medida (BRAS CR1).

En el laboratorio de CR1 se midió el mismo Genelec 8020c en cuatro orientaciones (giros de 90° en el
plano horizontal), con dos posiciones de altavoz y dos de micrófono. El directo sale casi siempre por
el meridiano horizontal; la reflexión del suelo sale hacia abajo y, al girar el altavoz, lo hace lejos
de los meridianos. Es la prueba que faltaba al ensayo 34.

Prueba de tipo D: geometría de los metadatos SOFA (suelo en z = 0), suelo de hormigón con la
absorción «initial estimate» de BRAS (|R| = sqrt(1 − α), sin fase), directividad del 8020c y ninguna
información de la IR salvo el instante del directo, que fija el origen de tiempos. La reflexión se lee
en una ventana centrada donde la geometría la predice (no se busca en la medida).

Se compara el cociente W/D (reflexión/directo) entre 1 y 4 kHz. La repetición con la puerta en otro
ángulo (DoorAngle3) mide el ruido de la propia medida."""
import sys, json
from pathlib import Path
import numpy as np
import h5py
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import *

RAIZ = Path(__file__).resolve().parents[1]
D_ = RAIZ / 'datos'
OUT = RAIZ / 'resultados'
OUT.mkdir(exist_ok=True)
F = np.arange(1000, 4001, 125.0)
CS = 343.2                                                     # 18,2 °C
SUELO = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0       # cota del suelo (m); 0 = metadatos SOFA
L_MAX = 87

# ---------- geometría ----------
with h5py.File(D_ / 'CR1_RIRs_DoorAngle1_Genelec8020c.sofa') as h:
    S = h['EmitterPosition'][:, :, 0]
    M = h['ReceiverPosition'][:, :, 0]
    VIEW = h['MeasurementView'][:]
    IR1 = h['Data.IR'][:, :, :, :4000].astype(float)          # (orientación, micro, altavoz, n)
with h5py.File(D_ / 'CR1_RIRs_DoorAngle3_Genelec8020c.sofa') as h:
    IR3 = h['Data.IR'][:, :, :, :4000].astype(float)
conc = np.loadtxt(D_ / 'mat_CR1_concrete.csv', delimiter=',')
R_suelo = np.sqrt(1 - np.interp(np.log(F), np.log(conc[0]), conc[1]))

def ejes(v):
    f = v / np.linalg.norm(v)
    l = np.array([-f[1], f[0], 0.0])
    return np.stack([f, l, np.cross(f, l)], 1)

# ---------- directividad del 8020c (meridianos completos + parches) ----------
T2, P2, H2f = carga_8020c()
f2 = np.fft.rfftfreq(4096, 1 / FS)
H2 = np.stack([np.interp(F, f2, H2f[i].real) + 1j * np.interp(F, f2, H2f[i].imag) for i in range(len(T2))])
mer = np.isin(P2, [0, 90, 180, 270]) | (T2 == 0) | (T2 == 180)
Tm, Pm, Hm = T2[mer], P2[mer], H2[mer]
vm = from_front_pole(Tm, Pm)

def centro_meridianos(h, fi):
    best = (np.inf, np.zeros(3))
    orden = np.lexsort((Tm, Pm))
    same = Pm[orden][1:] == Pm[orden][:-1]
    k = 2 * np.pi * fi / C
    for x in np.arange(-0.05, 0.2001, 0.005):
        for z in np.arange(-0.15, 0.1501, 0.005):
            c = np.array([x, 0, z])
            q = h[orden] * np.exp(-1j * k * (vm[orden] @ c))
            r = np.sum(abs(np.diff(q))[same] ** 2) / np.sum(abs(q) ** 2)
            if r < best[0]:
                best = (r, c)
    return best[1]
CENTROS = np.array([centro_meridianos(Hm[:, i], fi) for i, fi in enumerate(F)])

def en_meridiano(p, T, modo, h):
    s = Pm == p
    o = np.argsort(Tm[s]); t = Tm[s][o]; v = h[s][o]
    j = np.clip(np.searchsorted(t, T) - 1, 0, len(t) - 2); x = (T - t[j]) / (t[j + 1] - t[j])
    return (1 - x) * (db(v[j]) if modo == 'db' else v[j]) + x * (db(v[j + 1]) if modo == 'db' else v[j + 1])

def directividad(metodo, loc):
    T, P = [float(np.ravel(a)[0]) for a in front_pole(loc)]
    P %= 360
    if metodo == 'omni':
        return np.ones(len(F), complex)
    pv = 0.0 if (P <= 90 or P >= 270) else 180.0
    ph = 90.0 if P < 180 else 270.0
    wv = np.cos(np.radians(P)) ** 2
    if metodo == 'motor_niveles':
        nivel = np.array([wv * en_meridiano(pv, T, 'db', Hm[:, i]) + (1 - wv) * en_meridiano(ph, T, 'db', Hm[:, i]) for i in range(len(F))])
        return 10 ** (nivel / 20) + 0j
    if metodo == 'meridianos_complejo':
        out = np.empty(len(F), complex)
        for i, fi in enumerate(F):
            c = CENTROS[i]
            hc = Hm[:, i] * np.exp(-1j * 2 * np.pi * fi / C * (vm @ c))
            hv, hh = en_meridiano(pv, T, 'c', hc), en_meridiano(ph, T, 'c', hc)
            mix = 10 ** ((wv * db(hv) + (1 - wv) * db(hh)) / 20) * np.exp(1j * np.angle(wv * hv + (1 - wv) * hh))
            out[i] = mix * np.exp(1j * 2 * np.pi * fi / C * (loc @ c))
        return out
    if metodo == 'medida_subconjunto':          # solo si esa dirección existe en el subconjunto
        k = np.where((T2 == round(T)) & (P2 == round(P) % 360))[0]
        return H2[k[0]] if len(k) else None
    raise ValueError(metodo)

METODOS = ['omni', 'motor_niveles', 'meridianos_complejo', 'medida_subconjunto']

def ventana(ir, centro, L):
    n = np.arange(L) - (L - 1) / 2
    seg = np.interp(centro + n, np.arange(len(ir)), ir) * np.hanning(L)
    return np.array([np.sum(seg * np.exp(-2j * np.pi * fi * (n + (L - 1) / 2) / FS)) for fi in F])

def llegada_directo(ir):
    i = int(np.argmax(abs(ir[:2000])))
    a, b, c = abs(ir[i - 1]), abs(ir[i]), abs(ir[i + 1])
    return i + 0.5 * (a - c) / (a - 2 * b + c)

casos = []
for o in range(4):
    R = ejes(VIEW[o])
    for m in range(2):
        for s in range(2):
            src, rec = S[s], M[m]
            img = src * [1, 1, -1] + [0, 0, 2 * SUELO]
            rd, rf = np.linalg.norm(rec - src), np.linalg.norm(rec - img)
            dep_d = (rec - src) / rd
            dep_f = (rec - img) / rf * [1, 1, -1]
            loc_d, loc_f = R.T @ dep_d, R.T @ dep_f
            dn = (rf - rd) / CS * FS
            L = int(min(L_MAX, np.floor(dn * 0.95)))
            fila = dict(orientacion=o + 1, micro=m + 3, altavoz=s + 1, separacion_muestras=round(float(dn), 1), ventana=L,
                        T_suelo=round(float(np.ravel(front_pole(loc_f)[0])[0]), 1), P_suelo=round(float(np.ravel(front_pole(loc_f)[1])[0]) % 360, 1))
            medidas = {}
            # Origen de tiempos solo desde la geometría: BRAS compensa la latencia (Data.Delay = 0).
            t0 = rd / CS * FS
            for nombre, IR in [('puerta1', IR1), ('puerta3', IR3)]:
                ir = IR[o, m, s]
                medidas[nombre] = ventana(ir, t0 + dn, L) / ventana(ir, t0, L)
            # comprobaciones de geometría (no se usan en la predicción): máximos cerca de los instantes previstos
            ir = IR1[o, m, s]
            for clave, t in [('desvio_directo', t0), ('desvio_llegada_suelo_muestras', t0 + dn)]:
                zona = np.arange(int(round(t)) - 8, int(round(t)) + 9)
                fila[clave] = int(zona[np.argmax(abs(ir[zona]))] - round(t))
            fila['T_directo'] = round(float(np.ravel(front_pole(loc_d)[0])[0]), 1)
            pred = {}
            for met in METODOS:
                dd, df = directividad(met, loc_d), directividad(met, loc_f)
                if dd is None or df is None:
                    continue
                pred[met] = R_suelo * df / dd * rd / rf
            fila['medida'] = medidas
            fila['pred'] = pred
            casos.append(fila)

def puntuar(p, m):
    fase = float(np.mean(abs(np.angle(p * np.conj(m), deg=True))))
    suma = float(np.mean(abs(db(1 + p) - db(1 + m))))
    nmse = float(10 * np.log10(np.sum(abs(p - m) ** 2) / np.sum(abs(m) ** 2)))
    return dict(fase=fase, suma=suma, nmse=nmse)

res = dict(frecuencias=F.tolist(), casos=[], resumen={})
grupos = {'fuera_de_meridianos': lambda c: min(abs(((c['P_suelo'] + 45) % 90) - 45), 90) > 10 and 5 < c['T_suelo'] < 175,
          'en_meridianos': lambda c: not (min(abs(((c['P_suelo'] + 45) % 90) - 45), 90) > 10 and 5 < c['T_suelo'] < 175)}
for c in casos:
    d = {k: v for k, v in c.items() if k not in ('medida', 'pred')}
    d['repeticion'] = puntuar(c['medida']['puerta3'], c['medida']['puerta1'])
    d['metodos'] = {met: puntuar(p, c['medida']['puerta1']) for met, p in c['pred'].items()}
    res['casos'].append(d)
for g, cond in grupos.items():
    sel = [d for d, c in zip(res['casos'], casos) if cond(c)]
    if not sel:
        continue
    r = {'n': len(sel), 'repeticion_medida': {k: round(float(np.mean([d['repeticion'][k] for d in sel])), 2) for k in ('fase', 'suma', 'nmse')}}
    for met in ['omni', 'motor_niveles', 'meridianos_complejo']:
        r[met] = {k: round(float(np.mean([d['metodos'][met][k] for d in sel])), 2) for k in ('fase', 'suma', 'nmse')}
    res['resumen'][g] = r
sub = [d for d in res['casos'] if 'medida_subconjunto' in d['metodos']]
res['resumen']['con_medida_en_esa_direccion'] = {
    'n': len(sub), **{met: {k: round(float(np.mean([d['metodos'][met][k] for d in sub])), 2) for k in ('fase', 'suma', 'nmse')}
                      for met in ['motor_niveles', 'meridianos_complejo', 'medida_subconjunto']}} if sub else {}
res['desvio_llegada_suelo_muestras'] = [d['desvio_llegada_suelo_muestras'] for d in res['casos']]
res['desvio_directo_muestras'] = [d['desvio_directo'] for d in res['casos']]
(OUT / ('a_cr1_suelo.json' if SUELO == 0 else f'a_cr1_suelo_cota{SUELO:+.2f}.json')).write_text(json.dumps(res, indent=1, ensure_ascii=False))
print('desvío directo (muestras):', res['desvio_directo_muestras'], [d['T_directo'] for d in res['casos']])
print('desvío suelo (muestras):', res['desvio_llegada_suelo_muestras'])
c2 = [d for d in res['casos'] if d['altavoz'] == 2]
res['resumen']['solo_LS2_laboratorio'] = {'n': len(c2), 'repeticion_medida': {k: round(float(np.mean([d['repeticion'][k] for d in c2])), 2) for k in ('fase', 'suma', 'nmse')},
    **{m: {k: round(float(np.mean([d['metodos'][m][k] for d in c2])), 2) for k in ('fase', 'suma', 'nmse')} for m in ['omni', 'motor_niveles', 'meridianos_complejo']}}
(OUT / ('a_cr1_suelo.json' if SUELO == 0 else f'a_cr1_suelo_cota{SUELO:+.2f}.json')).write_text(json.dumps(res, indent=1, ensure_ascii=False))
print('cota', SUELO, json.dumps(res['resumen']['solo_LS2_laboratorio'], ensure_ascii=False))
