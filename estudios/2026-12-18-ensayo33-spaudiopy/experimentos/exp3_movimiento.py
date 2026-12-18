"""Experimento 3: fuente en movimiento. Fundido entre IR (como tvconv de SAF) frente a línea de
retardo fraccionario variable (Lagrange de orden 3). Campo libre, sin sala, como en el ensayo 32.
Uso: python exp3_movimiento.py <carpeta resultados>"""
import sys, os, json
import numpy as np
from scipy.signal import stft
import spaudiopy as spa

FS, C = 48000, 343.0

def tono(f, n): return np.sin(2 * np.pi * f * np.arange(n) / FS)

def lagrange3(x, d):
    """Lee x con un retardo fraccionario d[n] (muestras) distinto en cada muestra (interpolación de Lagrange de orden 3)."""
    n = np.arange(len(x)); t = n - d
    i = np.floor(t).astype(int); a = t - i
    xp = np.concatenate([np.zeros(4), x, np.zeros(4)])
    g = lambda k: xp[np.clip(i + k + 4, 0, len(xp) - 1)]
    return (g(-1) * (-a * (a - 1) * (a - 2) / 6) + g(0) * ((a + 1) * (a - 1) * (a - 2) / 2)
            + g(1) * (-(a + 1) * a * (a - 2) / 2) + g(2) * ((a + 1) * a * (a - 1) / 6))

def sinc_var(x, d, taps=64, beta=8.0):
    """Referencia de alta precisión: retardo fraccionario variable con sinc enventanado (Kaiser), 64 coeficientes."""
    t = np.arange(len(x)) - d
    i0 = np.floor(t).astype(int); a = t - i0
    xp = np.concatenate([np.zeros(taps), x, np.zeros(taps)])
    y = np.zeros(len(x)); h = taps // 2
    for k in range(-h + 1, h + 1):
        arg = k - a
        w = np.i0(beta * np.sqrt(np.clip(1 - (arg / h) ** 2, 0, 1))) / np.i0(beta)
        y += xp[np.clip(i0 + k + taps, 0, len(xp) - 1)] * np.sinc(arg) * w
    return y

def fundido(x, r, bloque):
    """Convolución por bloques con la IR de la posición al empezar cada bloque, y fundido lineal
    de la IR anterior a la nueva a lo largo del bloque (esquema de tvconv)."""
    y = np.zeros_like(x)
    for b0 in range(0, len(x), bloque):
        b1 = min(b0 + bloque, len(x))
        r_ant, r_nue = r[max(b0 - bloque, 0)], r[b0]
        g = np.arange(b1 - b0) / bloque
        seg = lambda rr: lagrange3(x, np.full(len(x), rr / C * FS))[b0:b1] / rr   # IR = retardo + 1/r
        y[b0:b1] = (1 - g) * seg(r_ant) + g * seg(r_nue)
    return y

def main(out):
    res = {}
    # 1) El caso del ensayo 32: dos IR separadas 5,44 cm, tono de 3.150 Hz, fundido de 20 ms.
    n = FS // 2; x = tono(3150, n); bloque = 960
    r = np.where(np.arange(n) < n // 2, 2.0, 2.0544)
    y_f = fundido(x, r, bloque)
    from scipy.signal import hilbert
    env = np.abs(hilbert(y_f))[int(0.1 * FS): int(0.4 * FS)]
    ref = np.median(env[: int(0.1 * FS)])
    res['ensayo32_caida_min_dB'] = float(20 * np.log10(env.min() / ref))
    phi = 2 * np.pi * 3150 * 0.0544 / C
    res['ensayo32_teoria_dB'] = float(20 * np.log10(abs(np.cos(phi / 2))))
    # 2) Movimiento continuo a 1 m/s alejándose, ruido blanco: desviación espectral frente a la referencia ideal.
    rng = np.random.default_rng(1); n = FS * 2; x = rng.standard_normal(n)
    for v in [0.5, 1.0, 2.0]:
        r = 2.0 + v * np.arange(n) / FS
        ideal = sinc_var(x, r / C * FS) / r                     # referencia: retardo exacto muestra a muestra (Doppler incluido)
        fila = {}
        for nombre, y in [('retardo_variable_lagrange3', lagrange3(x, r / C * FS) / r)] + [(f'fundido_{int(1000*b/FS)}ms', fundido(x, r, b)) for b in (480, 960, 2400)]:
            _, _, Y = stft(y, FS, nperseg=2048, noverlap=1536); _, _, Ir = stft(ideal, FS, nperseg=2048, noverlap=1536)
            fb = np.fft.rfftfreq(2048, 1 / FS); sel = (fb > 100) & (fb < 16000)
            Y, Ir = Y[:, 8:-8], Ir[:, 8:-8]   # sin los bordes
            d = 20 * np.log10((np.abs(Y[sel]) + 1e-12) / (np.abs(Ir[sel]) + 1e-12))
            fila[nombre] = {'peor_hueco_dB': float(np.percentile(d, 0.1)), 'p95_abs_dB': float(np.percentile(np.abs(d), 95))}
        res[f'velocidad_{v}_m_s'] = fila
        print(v, 'm/s', {k: (round(w['peor_hueco_dB'], 1), round(w['p95_abs_dB'], 2)) for k, w in fila.items()}, flush=True)
    # 3) Regla de diseño: cambio de recorrido máximo entre IR para que el hueco del fundido no pase de X dB hasta 16 kHz.
    regla = {}
    for prof in [1, 3, 6]:
        x_ = np.arccos(10 ** (-prof / 20)); dtau = 2 * x_ / (2 * np.pi * 16000); dmm = dtau * C * 1000
        regla[f'{prof}_dB'] = {'recorrido_mm': round(dmm, 2), 'periodo_ms_a_1_m_s': round(dmm, 2), 'periodo_ms_a_2_m_s': round(dmm / 2, 2)}
    res['regla_16kHz'] = regla
    # 4) Comprobación del retardo fraccionario de spaudiopy (estático) frente al nuestro.
    h = spa.process.lagrange_delay(3, 0.3) if hasattr(spa.process, 'lagrange_delay') else None
    res['spaudiopy_lagrange_delay'] = None if h is None else [float(v) for v in np.ravel(h)]
    json.dump(res, open(os.path.join(out, 'exp3_movimiento.json'), 'w'), indent=1)
    print(json.dumps({k: res[k] for k in ('ensayo32_caida_min_dB', 'ensayo32_teoria_dB', 'regla_16kHz', 'spaudiopy_lagrange_delay')}, indent=1))

if __name__ == '__main__':
    main(sys.argv[1])
