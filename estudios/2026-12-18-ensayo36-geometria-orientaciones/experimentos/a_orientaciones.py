"""Ensayo 36 · A · ¿Explica la directividad lo que cambia al girar el altavoz en una sala medida?

En BRAS (CR1 y CR4) el mismo Genelec 8020c se midió en cuatro orientaciones sin moverlo. Entre
orientaciones solo cambia la dirección con la que cada camino sale del altavoz; la sala, los
materiales, el micrófono y la cadena de medida son los mismos. Por eso el cociente entre
orientaciones es una prueba de directividad pura: lo que ningún modelo de directividad explique
es error de la directividad o de la geometría de los caminos, no de los materiales.

Para cada ventana temporal centrada en un camino (directo, suelo, techo, paredes):
  · se sintetiza el tramo de respuesta con todos los caminos especulares de orden ≤ 2 de la
    geometría real de BRAS (leída del .skp), la respuesta en eje del 8020c y la directividad de
    cada modelo en la dirección de salida de cada camino;
  · se ajusta una sola ganancia compleja por frecuencia G(f), común a las cuatro orientaciones
    (absorbe sala, cadena y la parte de materiales que no cambia al girar);
  · el residuo Σ|X − G·P|² / Σ|X|² mide lo que el modelo no explica de la diferencia entre
    orientaciones.
Modelos: omnidireccional, niveles como el motor (mezcla cos² de los meridianos, sin fase), mezcla
compleja de meridianos con centro acústico (ensayo 34) y, cuando todas las direcciones de la
ventana están en el subconjunto medido, la propia medida anecoica.

Uso: python a_orientaciones.py CR1|CR4
"""
import os
import sys
import json
from pathlib import Path
import numpy as np
import h5py

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ)); sys.path.insert(0, str(RAIZ / 'experimentos'))
from comun import front_pole, from_front_pole, db, FS  # noqa: E402
import sala as sala_mod  # noqa: E402

BRAS = Path(os.environ.get('BRAS', RAIZ / 'datos' / 'bras'))      # carpeta «bras» de la copia local
CR1G = BRAS / '1_scene_descriptions-CR1/1 Scene descriptions/CR1 coupled rooms (laboratory and reverberation chamber)'
CR4G = BRAS / '1_scene_descriptions-CR4/1 Scene descriptions/CR4 large room (auditorium)'
MAT = BRAS / '3_surface_descriptions/3 Surface descriptions/_csv/initial_estimates'
SALAS = {
    'CR1': dict(skp=CR1G / 'Geometry/rooms/CR1_DoorAngle1.skp', prefijo='mat_CR1', sin_material='mat_CR1_concrete',
                sofa=[RAIZ / 'datos/CR1_RIRs_DoorAngle1_Genelec8020c.sofa', RAIZ / 'datos/CR1_RIRs_DoorAngle3_Genelec8020c.sofa'],
                emisores=[1], area_min=0.0, hasta_ms=8.0),
    'CR4': dict(skp=CR4G / 'Geometry/CR4_RIR_Genelec8020c.skp', prefijo='mat_CR4', sin_material=None,
                sofa=[CR4G / 'RIRs/CR4_RIRs_Genelec8020c.sofa'], emisores=[0, 1], area_min=1.0, hasta_ms=40.0),
}
CS = sala_mod.CS
NF = 4096
f = np.fft.rfftfreq(NF, 1 / FS)
k = 2 * np.pi * f / CS
BANDAS = [(1000, 2000), (2000, 4000), (4000, 8000)]
PRE, POST = 0.6e-3, 1.6e-3           # ventana alrededor de la llegada del camino objetivo (s)
METODOS = ['omni', 'motor_niveles', 'meridianos_complejo', 'medida']

# ---------------- directividad del 8020c ----------------
z = np.load(RAIZ / 'datos' / 'BRAS-8020-RS5.npz')
IDX = z['index']; T2, P2 = np.divmod(IDX, 360); T2 = T2.astype(float); P2 = P2.astype(float)
IRd = z['ir'].astype(float)
EJE = int(np.where(IDX == 0)[0][0])
PICO = int(np.argmax(abs(IRd[EJE])))
HABS = np.fft.rfft(IRd, n=NF, axis=-1) * np.exp(2j * np.pi * f * PICO / FS)[None, :]
HAX = HABS[EJE]
HREL = HABS / HAX
MER = np.isin(P2, [0, 90, 180, 270]) | (T2 == 0) | (T2 == 180)
Tm, Pm, Hm = T2[MER], P2[MER], HREL[MER]
vm = from_front_pole(Tm, Pm)


def centros():
    cache = RAIZ / 'resultados' / 'centros_8020c.npy'
    if cache.exists():
        return np.load(cache)
    orden = np.lexsort((Tm, Pm)); same = Pm[orden][1:] == Pm[orden][:-1]
    xs = np.arange(-0.05, 0.2001, 0.005); zs = np.arange(-0.15, 0.1501, 0.005)
    X, Z = np.meshgrid(xs, zs, indexing='ij')
    C = np.stack([X.ravel(), np.zeros(X.size), Z.ravel()], 1)
    fg = np.geomspace(300, 16000, 40)
    kb = [int(np.argmin(abs(f - x))) for x in fg]
    out = []
    for b in kb:
        q = Hm[orden, b][:, None] * np.exp(-1j * k[b] * (vm[orden] @ C.T))
        r = np.sum(abs(np.diff(q, axis=0))[same] ** 2, 0) / np.sum(abs(q) ** 2, 0)
        out.append(C[np.argmin(r)])
    out = np.array(out)
    cb = np.stack([np.interp(np.log(np.maximum(f, 1)), np.log(f[kb]), out[:, i]) for i in range(3)], 1)
    np.save(cache, cb)
    return cb


CEN = centros()


def _merid(p, T):
    s = Pm == p; o = np.argsort(Tm[s]); t = Tm[s][o]
    j = int(np.clip(np.searchsorted(t, T) - 1, 0, len(t) - 2))
    x = (T - t[j]) / (t[j + 1] - t[j])
    return np.where(s)[0][o][j], np.where(s)[0][o][j + 1], x


def directividad(met, loc):
    """Respuesta relativa al eje en la dirección local `loc` (x delante, y izquierda, z arriba)."""
    T, P = front_pole(loc); T = float(T); P = float(P) % 360
    if met == 'omni':
        return np.ones(len(f), complex)
    if met == 'medida':
        i = np.where((T2 == round(T)) & (P2 == round(P) % 360))[0]
        return HREL[i[0]] if len(i) else None
    pv = 0.0 if (P <= 90 or P >= 270) else 180.0
    ph = 90.0 if P < 180 else 270.0
    wv = np.cos(np.radians(P)) ** 2
    out = []
    for p in (pv, ph):
        a, b, x = _merid(p, T)
        if met == 'motor_niveles':
            out.append((1 - x) * db(Hm[a]) + x * db(Hm[b]))
        else:
            ha = Hm[a] * np.exp(-1j * k * (CEN @ vm[a])); hb = Hm[b] * np.exp(-1j * k * (CEN @ vm[b]))
            out.append((1 - x) * ha + x * hb)
    if met == 'motor_niveles':
        return 10 ** ((wv * out[0] + (1 - wv) * out[1]) / 20) + 0j
    hv, hh = out
    mix = 10 ** ((wv * db(hv) + (1 - wv) * db(hh)) / 20) * np.exp(1j * np.angle(wv * hv + (1 - wv) * hh))
    return mix * np.exp(1j * k * (CEN @ loc))


def fuera_de_meridiano(loc):
    T, P = front_pole(loc); T = float(T); P = float(P) % 360
    if T < 5 or T > 175:
        return 0.0
    return float(min(abs(((P + 45) % 90) - 45), 45))


def ejes(v):
    fw = np.asarray(v, float); fw = fw / np.linalg.norm(fw)
    iz = np.array([-fw[1], fw[0], 0.0]); iz /= np.linalg.norm(iz)
    return np.stack([fw, iz, np.cross(fw, iz)], 1)


def reflexion(mat):
    p = MAT / (mat + '.csv')
    if not p.exists():                       # CR4: solo hay aquí las estimaciones ajustadas de BRAS
        p = MAT.parent / 'fitted_estimates' / (mat + '.csv')
    a = np.loadtxt(p, delimiter=',')
    return np.sqrt(1 - np.interp(np.log(np.maximum(f, 20)), np.log(a[0]), a[1]))


def tukey(n, a=0.5):
    w = np.ones(n); m = int(a * n / 2)
    if m > 0:
        r = 0.5 * (1 - np.cos(np.pi * np.arange(m) / m)); w[:m] = r; w[-m:] = r[::-1]
    return w


def niveles(X, P=None):
    """Nivel por banda y orientación relativo a la media de orientaciones (dB). Sin fase:
    no depende de la colocación exacta del altavoz al girarlo."""
    out = []
    for b in BANDAS:
        s = (f >= b[0]) & (f < b[1])
        e = 10 * np.log10(np.sum(abs(X[:, s]) ** 2, 1))
        out.append(e - e.mean())
    return np.array(out)                    # (bandas, orientaciones)


def puntuar_niveles(X, P):
    d = niveles(X) - niveles(P)
    return {'%d-%d' % b: round(float(np.sqrt(np.mean(d[i] ** 2))), 2) for i, b in enumerate(BANDAS)}


def puntuar(X, P):
    """X, P: (orientaciones, frecuencias). G común por frecuencia; residuo por banda."""
    G = np.sum(X * np.conj(P), 0) / np.maximum(np.sum(abs(P) ** 2, 0), 1e-30)
    E = X - G[None] * P
    out = {}
    for b in BANDAS:
        s = (f >= b[0]) & (f < b[1])
        out['%d-%d' % b] = dict(
            residuo_db=round(float(10 * np.log10(np.sum(abs(E[:, s]) ** 2) / np.sum(abs(X[:, s]) ** 2))), 2),
            nivel_db=round(float(np.mean(abs(db(X[:, s]) - db(G[None, s] * P[:, s])))), 2),
            fase_grados=round(float(np.mean(abs(np.angle(X[:, s] * np.conj(G[None, s] * P[:, s]), deg=True)))), 1))
    return out


def main(nombre):
    cfg = SALAS[nombre]
    sala = sala_mod.Sala(cfg['skp'], cfg['prefijo'], cfg['area_min'], cfg['sin_material'])
    R = {}
    medidas = []
    for p in cfg['sofa']:
        with h5py.File(p) as h:
            S = h['EmitterPosition'][:]; S = S[:, :, 0] if S.ndim == 3 else S
            M = h['ReceiverPosition'][:]; M = M[:, :, 0] if M.ndim == 3 else M
            VIEW = h['MeasurementView'][:]
            medidas.append(h['Data.IR'][:].astype(float))   # (orientación, receptor, emisor, n)
    casos = []
    for s in cfg['emisores']:
        for m in range(len(M)):
            cam = sala.caminos(S[s], M[m], 2)
            if not cam or cam[0]['orden'] != 0:
                continue                                     # sin visión directa: fuera
            t_dir = cam[0]['L'] / CS
            for c in cam:
                c['R'] = np.ones(len(f))
                for mat in c['materiales']:
                    if mat not in R:
                        R[mat] = reflexion(mat)
                    c['R'] = c['R'] * R[mat]
            objetivos = [c for c in cam if c['orden'] <= 1 and c['L'] / CS - t_dir <= cfg['hasta_ms'] / 1e3]
            # síntesis por modelo y orientación (todas las contribuciones, y cada una por separado)
            contrib = {}
            for met in METODOS:
                for o in range(len(VIEW)):
                    E = ejes(VIEW[o])
                    for ic, c in enumerate(cam):
                        h = directividad(met, E.T @ c['salida'])
                        contrib[met, o, ic] = None if h is None else h * HAX * c['R'] / c['L'] * np.exp(-1j * k * c['L'])
            for obj in objetivos:
                t0 = obj['L'] / CS
                n0 = int(np.floor((t0 - PRE) * FS)); n1 = int(np.ceil((t0 + POST) * FS))
                w = tukey(n1 - n0)
                def ventana(x):
                    return np.fft.rfft(x[n0:n1] * w, n=NF)
                # caminos que caen en la ventana (con margen por la duración de la respuesta del altavoz)
                dentro = [ic for ic, c in enumerate(cam) if t0 - PRE - 2e-3 <= c['L'] / CS <= t0 + POST]
                fila = dict(emisor=s + 1, receptor=m + 1, camino=obj['orden'], superficies=obj['materiales'],
                            retraso_ms=round((t0 - t_dir) * 1e3, 2), caminos_en_ventana=len(dentro))
                locs = [ejes(VIEW[o]).T @ obj['salida'] for o in range(len(VIEW))]
                fila['T'] = [round(float(front_pole(l)[0]), 1) for l in locs]
                fila['P'] = [round(float(front_pole(l)[1]) % 360, 1) for l in locs]
                fila['fuera_de_meridiano'] = [round(fuera_de_meridiano(l), 1) for l in locs]
                X = [np.stack([ventana(ir[o, m, s]) for o in range(len(VIEW))]) for ir in medidas]
                pred = {}
                for met in METODOS:
                    if any(contrib[met, o, ic] is None for o in range(len(VIEW)) for ic in dentro):
                        continue
                    Ps = []
                    for o in range(len(VIEW)):
                        y = np.fft.irfft(sum(contrib[met, o, ic] for ic in dentro), n=NF)
                        Ps.append(ventana(y))
                    pred[met] = np.stack(Ps)
                # parte de la energía prevista en la ventana que es del camino objetivo (modelo complejo)
                iobj = cam.index(obj)
                sb = (f >= 1000) & (f < 8000)
                solo = np.stack([ventana(np.fft.irfft(contrib['meridianos_complejo', o, iobj], n=NF)) for o in range(len(VIEW))])
                fila['aislamiento'] = round(float(np.sum(abs(solo[:, sb]) ** 2) / np.sum(abs(pred['meridianos_complejo'][:, sb]) ** 2)), 3)
                fila['metodos'] = {met: puntuar(X[0], P) for met, P in pred.items()}
                fila['niveles_rms_db'] = {met: puntuar_niveles(X[0], P) for met, P in pred.items()}
                fila['niveles_medidos_db'] = niveles(X[0]).round(2).tolist()
                if len(X) > 1:
                    fila['repeticion'] = puntuar(X[0], X[1])
                    fila['niveles_rms_db']['repeticion'] = puntuar_niveles(X[0], X[1])
                casos.append(fila)
                print(fila['emisor'], fila['receptor'], fila['camino'], [x[len(cfg['prefijo']) + 1:] for x in fila['superficies']],
                      fila['retraso_ms'], fila['aislamiento'], fila['fuera_de_meridiano'],
                      {mm: list(v.values()) for mm, v in fila['niveles_rms_db'].items()})
    out = RAIZ / 'resultados' / ('a_orientaciones_%s.json' % nombre)
    out.write_text(json.dumps(dict(sala=nombre, bandas=['%d-%d' % b for b in BANDAS], ventana_ms=[-PRE * 1e3, POST * 1e3],
                                   casos=casos), indent=1, ensure_ascii=False))
    return casos


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'CR1')
