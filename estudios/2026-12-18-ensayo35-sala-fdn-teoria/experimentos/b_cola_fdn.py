"""Ensayo 35 · B · ¿Qué parte de RIR2FDN depende de la IR destino y cuánto error pone cada parte?

RIR2FDN (Dal Santo et al., DAFx24) separa un núcleo de FDN que no depende de la sala (seis retardos
593…1699 a 48 kHz, matriz optimizada para no colorear) de lo que sí depende: por banda, el tiempo de
caída T y el nivel inicial L, que estima DecayFitNet sobre la IR medida. Aquí se reproduce esa idea en
NumPy (sin el optimizador de color: matriz ortogonal aleatoria, una red por octava) y se compara:

  R: T y L medidos en la propia IR (techo del método; prueba de tipo R),
  D: T de Eyring con la geometría y los materiales «initial estimate» de BRAS y L por balance de
     potencia respecto del directo (sin mirar la cola medida; prueba de tipo D).

Datos: BRAS CR1, altavoz LS2 (en el laboratorio), micrófonos MP3 y MP4, cuatro orientaciones, puerta
casi cerrada (DoorAngle1) y más abierta (DoorAngle3)."""
import sys, json
from pathlib import Path
import numpy as np
import h5py
RAIZ = Path(__file__).resolve().parents[1]
D_ = RAIZ / 'datos'
OUT = RAIZ / 'resultados'
FS = 44100
BANDAS = np.array([125, 250, 500, 1000, 2000, 4000, 8000.0])
T_MEZCLA = 0.05
RETARDOS = np.round(np.array([593, 743, 929, 1153, 1399, 1699]) * FS / 48000).astype(int)

def octava(x, fc, n=None):
    n = n or len(x)
    X = np.fft.rfft(x, n)
    f = np.fft.rfftfreq(n, 1 / FS)
    lo, hi = fc / np.sqrt(2), fc * np.sqrt(2)
    t = np.log2(np.maximum(f, 1e-9))
    w = np.clip((t - np.log2(lo)) / 0.2 + 0.5, 0, 1) * np.clip((np.log2(hi) - t) / 0.2 + 0.5, 0, 1)
    return np.fft.irfft(X * w, n)[:len(x)]

def edc_db(y, inicio):
    e = y[inicio:] ** 2
    ruido = np.mean(y[-len(y) // 10:] ** 2)
    e = np.maximum(e - ruido, 0)
    # recorte donde la envolvente suavizada cae al nivel del ruido
    env = np.convolve(y[inicio:] ** 2, np.ones(441) / 441, 'same')
    fin = np.argmax(env < 2 * ruido) or len(e)
    c = np.cumsum(e[:fin][::-1])[::-1]
    return 10 * np.log10(np.maximum(c, 1e-30)), fin

def ajuste_T(edc, a=-5, b=-25):
    d = edc - edc[0]
    i, j = np.argmax(d <= a), np.argmax(d <= b)
    if j <= i + 10:
        return np.nan
    t = np.arange(i, j) / FS
    p = np.polyfit(t, d[i:j], 1)
    return -60 / p[0]

def fdn(T, n):
    """Una red por octava con ganancias por línea 10^(-3 m / (fs T)); bloques del menor retardo."""
    rng = np.random.default_rng(3)
    A, _ = np.linalg.qr(rng.normal(size=(6, 6)))
    b = rng.choice([-1, 1], 6) / np.sqrt(6); c = rng.choice([-1, 1], 6) / np.sqrt(6)
    out = np.zeros(n)
    for k, fc in enumerate(BANDAS):
        g = 10 ** (-3 * RETARDOS / (FS * T[k]))
        L = RETARDOS.max() + 1
        buf = np.zeros((6, n + L))
        B = RETARDOS.min()
        y = np.zeros(n)
        u = np.zeros(n); u[0] = 1
        for s in range(0, n, B):
            e = min(B, n - s)
            idx = np.arange(s, s + e)
            sal = np.stack([buf[i, idx] for i in range(6)])          # salidas de las líneas
            y[idx] = c @ sal
            ent = A @ (g[:, None] * sal) + b[:, None] * u[idx]
            for i in range(6):
                buf[i, idx + RETARDOS[i]] = ent[i]
        out += octava(y, fc)
    return out

def bandas_de(y, inicio):
    res = []
    for fc in BANDAS:
        yb = octava(y, fc)
        edc, fin = edc_db(yb, inicio)
        res.append(dict(T=ajuste_T(edc), edc=edc, fin=fin))
    return res

# ---------- D: Eyring con la geometría y los materiales de BRAS ----------
V, S = 102.3, 194.7
mat = {k: np.loadtxt(D_ / f'mat_CR1_{k}.csv', delimiter=',') for k in ['absorber', 'tablesEquipment', 'concrete', 'paintedConcrete']}
areas = {'absorber': 12.70, 'tablesEquipment': 36.15, 'concrete': 34.0}
areas['paintedConcrete'] = S - sum(areas.values())                       # suposición: resto pintado
alfa = sum(areas[k] * np.interp(BANDAS, mat[k][0], mat[k][1]) for k in areas) / S
m_aire = np.array([0.0001, 0.0003, 0.0006, 0.0012, 0.0025, 0.0065, 0.022])   # 1/m, ~18 °C y 48 %
T_eyring = 0.161 * V / (-S * np.log(1 - alfa) + 4 * m_aire * V)
A_eq = -S * np.log(1 - alfa) + 4 * m_aire * V

res = dict(bandas=BANDAS.tolist(), retardos=RETARDOS.tolist(), T_eyring=np.round(T_eyring, 3).tolist(), casos=[])
for puerta in ['DoorAngle1', 'DoorAngle3']:
    with h5py.File(D_ / f'CR1_RIRs_{puerta}_Genelec8020c.sofa') as h:
        IR = h['Data.IR'][:, :, 1, :].astype(float)                       # altavoz LS2
        Sx = h['EmitterPosition'][1, :, 0]; Mx = h['ReceiverPosition'][:, :, 0]
    for o in range(4):
        for m in range(2):
            ir = IR[o, m]
            r = np.linalg.norm(Mx[m] - Sx)
            n0 = int(round(r / 343.2 * FS))
            ini = n0 + int(T_MEZCLA * FS)
            med = bandas_de(ir, ini)
            # energía del directo por banda (ventana de 2,5 ms), para referir los niveles
            dirE = np.array([np.sum(octava(ir, fc)[n0 - 20:n0 + 90] ** 2) for fc in BANDAS])
            T_med = np.array([b['T'] for b in med])
            L_med = np.array([b['edc'][0] for b in med])                     # dB, energía desde 50 ms
            # nivel D: campo difuso de Eyring respecto del directo, Q = 1 (sin directividad: conservador)
            ratio_D = 16 * np.pi * r ** 2 / A_eq * np.exp(-6.91 * T_MEZCLA / T_eyring)
            L_D = 10 * np.log10(dirE * ratio_D)
            fila = dict(puerta=puerta, orientacion=o + 1, micro=m + 3, distancia=round(float(r), 2),
                        T_medido=np.round(T_med, 3).tolist())
            for nombre, T, L in [('R', T_med, L_med), ('D', T_eyring, L_D)]:
                cola = fdn(T, len(ir) - ini)
                sint = bandas_de(np.r_[np.zeros(ini), cola], ini)
                err = {}
                for k in range(len(BANDAS)):
                    e_m = med[k]['edc']; e_s = sint[k]['edc'] - sint[k]['edc'][0] + L[k]
                    for t in [0.05, 0.15, 0.35]:
                        i = int(t * FS)
                        if i < min(len(e_m), len(e_s)) - 1 and e_m[i] - e_m[0] > -50:
                            err.setdefault(f'{int(t*1000)}ms', []).append(float(e_s[i] - e_m[i]))
                fila[nombre] = {kk: round(float(np.mean(np.abs(v))), 2) for kk, v in err.items()}
                fila[nombre + '_T_sint'] = np.round([b['T'] for b in sint], 3).tolist()
            # densidad de ecos normalizada (Abel y Huang) entre 50 y 300 ms, medida y R
            def densidad(y):
                w = 1024; out = []
                for s0 in range(ini, ini + int(0.25 * FS) - w, w // 2):
                    seg = y[s0:s0 + w]; sd = np.std(seg)
                    out.append(np.mean(abs(seg) > sd) / 0.3173)
                return float(np.median(out))
            fila['densidad_medida'] = round(densidad(ir), 3)
            fila['densidad_fdn'] = round(densidad(np.r_[np.zeros(ini), fdn(T_med, len(ir) - ini)]), 3)
            res['casos'].append(fila)
            print(puerta, o + 1, m + 3, 'T med', np.round(T_med, 2), '| err R', fila['R'], '| err D', fila['D'],
                  '| densidad', fila['densidad_medida'], fila['densidad_fdn'])
def media(clave, puerta):
    filas = [c for c in res['casos'] if c['puerta'] == puerta]
    return {t: round(float(np.mean([c[clave][t] for c in filas if t in c[clave]])), 2) for t in filas[0][clave]}
res['resumen'] = {p: dict(R=media('R', p), D=media('D', p),
                          T_medio=np.round(np.nanmean([c['T_medido'] for c in res['casos'] if c['puerta'] == p], 0), 3).tolist())
                  for p in ['DoorAngle1', 'DoorAngle3']}
(OUT / 'b_cola_fdn.json').write_text(json.dumps(res, indent=1))
print('T Eyring', res['T_eyring']); print(json.dumps(res['resumen'], indent=1))
