"""E3 · Sala construida desde cero: ¿cuánto cambia la respuesta temprana en el asiento según cómo se
represente la directividad del altavoz?

Se construye un estudio rectangular (como en el editor), con un par estéreo de 8030C orientados al
oyente. Se calculan el directo y las reflexiones hasta segundo orden (fuentes imagen, paredes con
|R| = 0,8 sin fase propia) para aislar el efecto de la directividad. Cada trayectoria sale del altavoz
en una dirección; la «verdad» es la medición del 8030C en la dirección medida más próxima (rejilla
de 5°, corregida de reloj por anillo) y todos los métodos se evalúan exactamente en esa misma
dirección. Así el error que se mide es solo el de la representación.

Métodos: omnidireccional, respuesta del eje para todo, niveles como el motor actual (meridianos,
sin fase), mezcla compleja de meridianos con centro, armónicos de orden 10 con la esfera de 10°."""
import sys, json
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import *
OUT = Path(__file__).resolve().parents[1] / 'resultados'

# ---------- datos de directividad en todas las frecuencias útiles ----------
A, E, Hf, _ = carga_8030c(corregir=True)
f = np.fft.rfftfreq(NFFT, 1 / FS)
banda = (f >= 200) & (f <= 16000)
fs_ = f[banda]
H = Hf[:, :, banda]                                            # (72, 37, F)
V = vec(A, E)
ai, ei = np.meshgrid(np.arange(72), np.arange(37), indexing='ij')
w = np.cos(E)
CENTRO = np.array([0.065, 0.0, 0.045])                         # mediana de E1 entre 1 y 16 kHz

def rot(yaw, pitch):
    """Ejes del altavoz en el mundo: columnas = (delante, izquierda, arriba)."""
    cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
    fwd = np.array([cy * cp, sy * cp, sp])
    left = np.array([-sy, cy, 0.0])
    up = np.cross(fwd, left)
    return np.stack([fwd, left, up], 1)

def imagenes(src, room, orden=2):
    L = np.array(room)
    out = []
    for nx in range(-orden, orden + 1):
        for ny in range(-orden, orden + 1):
            for nz in range(-orden, orden + 1):
                for px in (0, 1):
                    for py in (0, 1):
                        for pz in (0, 1):
                            refl = abs(2 * nx - px) + abs(2 * ny - py) + abs(2 * nz - pz)
                            if refl > orden:
                                continue
                            img = np.array([(1 - 2 * px) * src[0] + 2 * nx * L[0],
                                            (1 - 2 * py) * src[1] + 2 * ny * L[1],
                                            (1 - 2 * pz) * src[2] + 2 * nz * L[2]])
                            # dirección de salida: espejo del vector imagen→oyente según las paridades
                            out.append((img, refl, np.array([1 - 2 * px, 1 - 2 * py, 1 - 2 * pz])))
    return out

def caminos(src, R, rec, room):
    res = []
    for img, refl, s in imagenes(src, room):
        d = rec - img
        r = np.linalg.norm(d)
        salida_mundo = s * d / r                               # dirección con la que sale del altavoz real
        local = R.T @ salida_mundo
        res.append((r, refl, local))
    return res

# ---------- métodos de directividad (valores en la dirección medida más próxima) ----------
ESTRICTO = len(sys.argv) > 1 and sys.argv[1] == 'estricto'
def indice_mas_proximo(v):
    s = V.reshape(-1, 3) @ v
    if ESTRICTO:      # solo direcciones que ningún método ha visto (fuera de la rejilla de 10° y de los meridianos)
        s = np.where((~tr10 & ~mer_pts & (ai <= 36)).ravel(), s, -9)
    i = np.argmax(s)
    return np.unravel_index(i, V.shape[:2])

T_all, P_all = front_pole(V)
P_all = np.round(P_all, 6) % 360
Pr = np.round(P_all / 90) * 90 % 360
mer = ((ei == 18) | (ai == 0) | (ai == 36)) & np.isclose(P_all, Pr, atol=1e-6)
mer = mer | (T_all < 1e-6) | (T_all > 180 - 1e-6)
mer_pts = mer & ((ai <= 36) | (ei == 18))
tr10 = (ai % 2 == 0) & (ei % 2 == 0) & (ei > 0) & (ei < 36) | ((ai == 0) & ((ei == 0) | (ei == 36)))
Y10 = sh_matriz(V[tr10], 10)
coef10 = ajuste_sh(Y10, trasladar(H[tr10], V[tr10], fs_, CENTRO), w[tr10])
coef10_db = ajuste_sh(Y10, db(H[tr10]), w[tr10])
vm = from_front_pole(T_all[mer_pts], Pr[mer_pts])
Hm_c = trasladar(H[mer_pts], vm, fs_, CENTRO)

Tm_, Pm_ = T_all[mer_pts], Pr[mer_pts]
def mezcla(Hm, T, P, modo):
    """Mezcla cos²P entre semimeridianos, vectorizada en frecuencia (Hm: puntos × F)."""
    def en(p):
        s = Pm_ == p
        o = np.argsort(Tm_[s]); t = Tm_[s][o]; h = Hm[s][o]
        j = np.clip(np.searchsorted(t, T) - 1, 0, len(t) - 2); x = (T - t[j]) / (t[j + 1] - t[j])
        if modo == 'db':
            return (1 - x) * db(h[j]) + x * db(h[j + 1])
        return (1 - x) * h[j] + x * h[j + 1]
    pv = 0.0 if (P <= 90 or P >= 270) else 180.0
    ph = 90.0 if P < 180 else 270.0
    wv = np.cos(np.radians(P)) ** 2
    hv, hh = en(pv), en(ph)
    if modo == 'db':
        return 10 ** ((wv * hv + (1 - wv) * hh) / 20)
    return 10 ** ((wv * db(hv) + (1 - wv) * db(hh)) / 20) * np.exp(1j * np.angle(wv * hv + (1 - wv) * hh))

def directividad(metodo, idx):
    v = V[idx][None, :]
    if metodo == 'verdad':
        return H[idx]
    if metodo == 'omni':
        return np.ones(len(fs_), complex)
    if metodo == 'eje':
        return H[0, 18]
    T, P = [float(np.ravel(x)[0]) for x in front_pole(v)]
    P %= 360
    if metodo == 'motor_niveles':          # el motor no aplica fase: queda la del eje
        return mezcla(H[mer_pts], T, P, 'db') * H[0, 18] / abs(H[0, 18])
    if metodo == 'meridianos_complejo':
        return restaurar(mezcla(Hm_c, T, P, 'c')[None, :], v, fs_, CENTRO)[0]
    if metodo == 'sh10':
        return restaurar(sh_matriz(v, 10) @ coef10, v, fs_, CENTRO)[0]
    if metodo == 'sh10_hibrido':      # complejo hasta 5 kHz; encima, nivel por armónicos y fase del centro
        y = sh_matriz(v, 10)
        comp = restaurar(y @ coef10, v, fs_, CENTRO)[0]
        mod = 10 ** ((y @ coef10_db)[0] / 20) * np.exp(1j * (2 * np.pi * fs_ / C) * (v @ CENTRO)[0])
        x = np.clip((fs_ - 4000) / 2000, 0, 1)
        return (1 - x) * comp + x * mod
    raise ValueError(metodo)

METODOS = ['omni', 'motor_niveles', 'meridianos_complejo', 'sh10', 'sh10_hibrido']

def escena(nombre, room, altavoces, oyentes, beta=0.8):
    cache = {}
    filas = []
    fuera = dict(total=0.0, fuera=0.0)
    for oy in oyentes:
        Hs = {m: np.zeros(len(fs_), complex) for m in ['verdad'] + METODOS}
        for src in altavoces:
            pos, yaw, pitch = src
            R = rot(yaw, pitch)
            for r, refl, local in caminos(pos, R, oy, room):
                idx = indice_mas_proximo(local)
                T, P = front_pole(local)
                peso = (beta ** refl / r) ** 2
                fuera['total'] += peso
                if T > 10 and T < 170 and min(abs(((P + 45) % 90) - 45), 90) > 10:
                    fuera['fuera'] += peso
                fase = np.exp(-2j * np.pi * fs_ * r / C) * beta ** refl / r
                for m in ['verdad'] + METODOS:
                    k = (m, idx)
                    if k not in cache:
                        cache[k] = directividad(m, idx)
                    Hs[m] += cache[k] * fase
        filas.append(Hs)
    if nombre == 'estereo' and not ESTRICTO:
        c = 4                                                     # oyente central, a la altura del oído
        np.savez_compressed(OUT / 'e3_asiento_central.npz', f=fs_, **{m: filas[c][m] for m in ['verdad'] + METODOS})
    # métricas: nivel por sextos de octava y NMSE complejo, en dos zonas
    out = {}
    zonas = {'200-5000': fs_ <= 5000, '5000-16000': fs_ > 5000}
    sext = np.exp(np.arange(np.log(200), np.log(16000), np.log(2) / 6))
    for m in METODOS:
        d = {}
        for z, s in zonas.items():
            nm, lv, dips_ok, dips, falsos = [], [], 0, 0, 0
            for Hs in filas:
                t, p = Hs['verdad'][s], Hs[m][s]
                nm.append(np.sum(abs(p - t) ** 2) / np.sum(abs(t) ** 2))
                lv.append(np.mean(abs(db(p) - db(t))))
                # valles reales de al menos 6 dB respecto a su entorno de 1/3 oct., acertados a ±1/12 oct.
                ft = fs_[s]
                ref = np.array([np.mean(abs(t[(ft > x / 2 ** (1 / 6)) & (ft < x * 2 ** (1 / 6))]) ** 2) for x in ft])
                prof = db(t) - 10 * np.log10(ref)
                vt = np.where((prof < -6) & (np.r_[False, db(t)[1:-1] < db(t)[:-2], False] & np.r_[False, db(t)[1:-1] < db(t)[2:], False]))[0]
                refp = np.array([np.mean(abs(p[(ft > x / 2 ** (1 / 6)) & (ft < x * 2 ** (1 / 6))]) ** 2) for x in ft])
                profp = db(p) - 10 * np.log10(refp)
                for i in vt:
                    dips += 1
                    cerca = (ft > ft[i] / 2 ** (1 / 12)) & (ft < ft[i] * 2 ** (1 / 12))
                    dips_ok += bool((profp[cerca] < -6).any())
                vp = np.where((profp < -6) & (np.r_[False, db(p)[1:-1] < db(p)[:-2], False] & np.r_[False, db(p)[1:-1] < db(p)[2:], False]))[0]
                falsos += sum(not ((prof[(ft > ft[i] / 2 ** (1 / 12)) & (ft < ft[i] * 2 ** (1 / 12))] < -6).any()) for i in vp)
            d[z] = dict(nmse_db=round(float(10 * np.log10(np.mean(nm))), 2), nivel=round(float(np.mean(lv)), 2),
                        valles_reales=dips, valles_acertados=dips_ok, valles_falsos=int(falsos))
        out[m] = d
    out['energia_fuera_de_meridianos'] = round(fuera['fuera'] / fuera['total'], 3)
    return out

room = (6.0, 4.5, 2.8)
L = 1.73
izq = np.array([1.2, 2.25 + 1.0, 1.2]); der = np.array([1.2, 2.25 - 1.0, 1.2])
oy0 = np.array([1.2 + L, 2.25, 1.2])
def apunta(src, tgt):
    d = tgt - src
    return (src, np.arctan2(d[1], d[0]), np.arctan2(d[2], np.hypot(d[0], d[1])))
oyentes = [oy0 + np.array([dx, dy, dz]) for dx in (-0.3, 0, 0.3) for dy in (-0.3, 0, 0.3) for dz in (0, -0.1)]
salida = {}
salida['estudio_estereo_a_oido'] = escena('estereo', room, [apunta(izq, oy0), apunta(der, oy0)], oyentes)
# Variante: altavoces altos (1,7 m) inclinados hacia el oído, oyente sentado (1,1 m)
oy1 = np.array([1.2 + L, 2.25, 1.1])
izq2, der2 = izq + [0, 0, 0.5], der + [0, 0, 0.5]
salida['altavoces_altos_inclinados'] = escena('altos', room, [apunta(izq2, oy1), apunta(der2, oy1)],
                                              [oy1 + np.array([dx, dy, 0]) for dx in (-0.3, 0, 0.3) for dy in (-0.3, 0, 0.3)])
# Variante: un solo altavoz cerca de una esquina sin orientar (girado 0°)
salida['monitor_en_esquina_sin_girar'] = escena('esquina', room, [(np.array([0.6, 0.6, 1.0]), 0.0, 0.0)],
                                                [np.array([3.0, 2.0, 1.2]) + np.array([dx, dy, 0]) for dx in (-0.3, 0, 0.3) for dy in (-0.3, 0, 0.3)])
(OUT / ('e3_sala_construida_estricto.json' if ESTRICTO else 'e3_sala_construida.json')).write_text(json.dumps(salida, indent=1, ensure_ascii=False))
for esc, d in salida.items():
    print(f'== {esc} · energía temprana fuera de los meridianos (>10°): {d["energia_fuera_de_meridianos"]*100:.0f} %')
    for m in METODOS:
        print(f'   {m:20s}', '  '.join(f"{z}: {v['nmse_db']:6.1f} dB {v['nivel']:4.2f} dB valles {v['valles_acertados']}/{v['valles_reales']} falsos {v['valles_falsos']}" for z, v in d[m].items()))
