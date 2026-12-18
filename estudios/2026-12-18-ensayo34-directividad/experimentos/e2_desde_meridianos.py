"""E2 · ¿Cuánto se pierde cuando un altavoz solo tiene las polares horizontal y vertical (lo que
publica un fabricante y lo que guarda el catálogo)? Se reconstruye la esfera desde los cuatro
semimeridianos y se compara con las direcciones medidas fuera de ellos.

Métodos: (a) mezcla de niveles como speakerRadiation.js (sin fase), (b) mezcla compleja
referida al centro acústico, (c) armónicos regularizados ajustados solo con los meridianos,
(d) referencia con la esfera completa (SH orden 10 con centro, de E1).
Se aplica al 8030C (Jade, corregido de reloj por anillo) y, como segundo altavoz, al 8020c de BRAS,
cuyo subconjunto contiene los meridianos completos y algunos parches fuera de ellos."""
import sys, json
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import *
OUT = Path(__file__).resolve().parents[1] / 'resultados'


def centro_meridianos(Tm, Pm, Hm, f, xs=np.arange(-0.05, 0.2001, 0.005), zs=np.arange(-0.15, 0.1501, 0.005)):
    """Centro (x, 0, z) que hace más lisa la fase a lo largo de los meridianos (vecinos en T)."""
    best = (np.inf, np.zeros(3))
    v = from_front_pole(Tm, Pm)
    orden = np.lexsort((Tm, Pm))
    k = 2 * np.pi * f / C
    for x in xs:
        for z in zs:
            c = np.array([x, 0, z])
            h = Hm[orden] * np.exp(-1j * k * (v[orden] @ c))
            same = Pm[orden][1:] == Pm[orden][:-1]
            r = np.sum(abs(np.diff(h))[same] ** 2) / np.sum(abs(h) ** 2)
            if r < best[0]:
                best = (r, c)
    return best[1]


def valor_meridiano(Tm, Pm, Hm, T, P, modo):
    """Interpola a lo largo de un semimeridiano (P fijo) en el ángulo T."""
    out = np.empty(len(T), complex)
    for p in np.unique(P):
        s = Pm == p
        o = np.argsort(Tm[s])
        t, h = Tm[s][o], Hm[s][o]
        q = P == p
        if modo == 'db':
            out[q] = np.interp(T[q], t, db(h))
        else:
            out[q] = np.interp(T[q], t, h.real) + 1j * np.interp(T[q], t, h.imag)
    return out


def reconstruir(Tm, Pm, Hm, T, P, modo):
    """Mezcla con peso cos²P entre el semimeridiano vertical y el horizontal más cercanos."""
    Pv = np.where((P <= 90) | (P >= 270), 0.0, 180.0)
    Ph = np.where(P < 180, 90.0, 270.0)
    wv = np.cos(np.radians(P)) ** 2
    hv = valor_meridiano(Tm, Pm, Hm, T, Pv, modo)
    hh = valor_meridiano(Tm, Pm, Hm, T, Ph, modo)
    if modo == 'db':
        return 10 ** ((wv * hv.real + (1 - wv) * hh.real) / 20) + 0j
    nivel = wv * db(hv) + (1 - wv) * db(hh)
    fase = np.angle(wv * hv + (1 - wv) * hh)
    return 10 ** (nivel / 20) * np.exp(1j * fase)


def evalua(Tm, Pm, Hm, T, P, Htrue, f, w, completo=None):
    res = {}
    # (a) motor actual: niveles mezclados, sin fase
    pred = np.stack([reconstruir(Tm, Pm, Hm[:, i], T, P, 'db') for i in range(len(f))], 1)
    res['motor_niveles'] = metricas(pred, Htrue, w)
    # (b) mezcla compleja referida al centro estimado solo con los meridianos
    pred = np.empty_like(Htrue)
    vte = from_front_pole(T, P)
    vm = from_front_pole(Tm, Pm)
    centros = []
    for i, fi in enumerate(f):
        c = centro_meridianos(Tm, Pm, Hm[:, i], fi)
        centros.append(c)
        hm = trasladar(Hm[:, [i]], vm, np.array([fi]), c)[:, 0]
        r = reconstruir(Tm, Pm, hm, T, P, 'c')
        pred[:, i] = restaurar(r[:, None], vte, np.array([fi]), c)[:, 0]
    res['mezcla_compleja_centro'] = metricas(pred, Htrue, w)
    # (c) armónicos orden 10 con fuerte regularización, solo meridianos (con el mismo centro)
    Ym, Yt = sh_matriz(vm, 10), sh_matriz(vte, 10)
    pred = np.empty_like(Htrue)
    for i, fi in enumerate(f):
        hm = trasladar(Hm[:, [i]], vm, np.array([fi]), centros[i])
        coef = ajuste_sh(Ym, hm, lam=1e-1)
        pred[:, [i]] = restaurar(Yt @ coef, vte, np.array([fi]), centros[i])
    res['sh10_meridianos'] = metricas(pred, Htrue, w)
    if completo is not None:
        res['sh10_esfera_completa'] = metricas(completo, Htrue, w)
    return res, np.array(centros)


def resumen(res, f):
    zonas = {'250-1000': (f >= 250) & (f <= 1000), '1250-5000': (f >= 1250) & (f <= 5000), '6300-16000': f >= 6300}
    return {m: {z: dict(nmse_db=round(float(d['nmse_db'][s].mean()), 2), nivel=round(float(d['nivel'][s].mean()), 2),
                        fase=round(float(d['fase'][s].mean()), 1)) for z, s in zonas.items()} for m, d in res.items()}


salida = {}
# ---------------- 8030C ----------------
A, E, Hf, _ = carga_8030c(corregir=True)
kb, fb = bins(TERCIOS)
H = Hf[:, :, kb]
V = vec(A, E)
T, P = front_pole(V)
T, P = np.round(T, 6), np.round(P, 6) % 360
ai, ei = np.meshgrid(np.arange(72), np.arange(37), indexing='ij')
mer = (ei == 18) | (ai == 0) | (ai == 36)                     # horizontal y vertical (delante y detrás)
Pr = np.round(P / 90) * 90 % 360
mer = mer & np.isclose(P, Pr, atol=1e-6) | (T < 1e-6) | (T > 180 - 1e-6)
mer_pts = mer & ((ai <= 36) | (ei == 18))
te = (ai <= 36) & ~mer & (ei > 0) & (ei < 36) & ~((ai % 2 == 0) & (ei % 2 == 0))   # fuera de la rejilla de 10°
# referencia: armónicos con la esfera completa (rejilla de 5° salvo la prueba) y centro por frecuencia
w = np.cos(E)
tr_full = (ai % 2 == 0) & (ei % 2 == 0) & (ei > 0) & (ei < 36) | ((ai == 0) & ((ei == 0) | (ei == 36)))   # rejilla de 10° como en E1
Y10tr, Y10te = sh_matriz(V[tr_full], 10), sh_matriz(V[te], 10)
e1 = json.loads((OUT / 'e1_orden_y_centro_corregida.json').read_text())
ref = np.empty((te.sum(), len(fb)), complex)
for i, fi in enumerate(fb):
    c = np.array(e1['centros_mm'][i]) / 1000
    h = trasladar(H[tr_full][:, [i]], V[tr_full], np.array([fi]), c)
    ref[:, [i]] = restaurar(Y10te @ ajuste_sh(Y10tr, h, w[tr_full]), V[te], np.array([fi]), c)
res, cen = evalua(T[mer_pts], Pr[mer_pts], H[mer_pts], T[te], P[te], H[te], fb, w[te], completo=ref)
salida['8030C'] = dict(n_meridianos=int(mer_pts.sum()), n_prueba=int(te.sum()), resumen=resumen(res, fb),
                       por_frecuencia={m: {k: np.round(v, 2).tolist() for k, v in d.items()} for m, d in res.items()},
                       centros_mm=np.round(cen * 1000).tolist())
print('8030C · meridianos', mer_pts.sum(), 'prueba', te.sum())
for m, d in salida['8030C']['resumen'].items():
    print(f'  {m:24s}', '  '.join(f"{z}: {v['nmse_db']:6.1f} dB {v['nivel']:4.2f} dB {v['fase']:5.1f}°" for z, v in d.items()))

# ---------------- 8020c (BRAS) ----------------
T2, P2, H2f = carga_8020c()
kb2, fb2 = bins(TERCIOS, n=4096)
H2 = H2f[:, kb2]
meridiano = np.isin(P2, [0, 90, 180, 270]) | (T2 == 0) | (T2 == 180)
vecino = np.isin(P2, [1, 91, 181, 271])
prueba = ~meridiano & ~vecino & (T2 > 0) & (T2 < 180)
w2 = np.sin(np.radians(T2[prueba]))
res2, cen2 = evalua(T2[meridiano], P2[meridiano], H2[meridiano], T2[prueba], P2[prueba], H2[prueba], fb2, w2)
salida['8020c_BRAS'] = dict(n_meridianos=int(meridiano.sum()), n_prueba=int(prueba.sum()),
                            T_prueba=[int(T2[prueba].min()), int(T2[prueba].max())], resumen=resumen(res2, fb2),
                            por_frecuencia={m: {k: np.round(v, 2).tolist() for k, v in d.items()} for m, d in res2.items()},
                            centros_mm=np.round(cen2 * 1000).tolist())
print('8020c · meridianos', meridiano.sum(), 'prueba', prueba.sum(), 'T', salida['8020c_BRAS']['T_prueba'])
for m, d in salida['8020c_BRAS']['resumen'].items():
    print(f'  {m:24s}', '  '.join(f"{z}: {v['nmse_db']:6.1f} dB {v['nivel']:4.2f} dB {v['fase']:5.1f}°" for z, v in d.items()))
(OUT / 'e2_desde_meridianos.json').write_text(json.dumps(salida, indent=1))
