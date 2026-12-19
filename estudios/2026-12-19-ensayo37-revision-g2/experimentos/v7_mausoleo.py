"""Revisión · V7 · T20 a 63 Hz de la IR medida del mausoleo de Hamilton (estudios 35 y 40).

IR estéreo ORTF de York (Dr. Damian T. Murphy, Universidad de York, CC BY 4.0), copia local de la
web. No se publica el audio, solo las cifras. Método descrito en el estudio 35, reescrito aquí:
  · recorte desde 10 ms antes del directo; ventana de 13 s (y 10 s) con rampa final de 150 ms;
  · filtro de fase cero en frecuencia, paso 50–80 Hz con transiciones coseno 44,5–50 y 80–89 Hz;
  · integración inversa de Schroeder y recta entre −5 y −25 dB; T20 = −60/pendiente.
Variante: misma cuenta restando antes la energía de ruido medida en el último segundo y medio del
archivo (método de Chu), para ver cuánto pesa el truncamiento.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import RES, GENELEC, HAMILTON, DESFASE_ANILLO

import json, wave
from pathlib import Path
import numpy as np

OUT = RES
RUTA = str(HAMILTON)
w = wave.open(RUTA)
fs, n, ch, sw = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
b = np.frombuffer(w.readframes(n), np.uint8).reshape(-1, sw)
assert sw == 3
v = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8) | (b[:, 2].astype(np.int32) << 16))
v = np.where(v >= 2 ** 23, v - 2 ** 24, v).reshape(-1, ch).T / 2 ** 23
print('fs', fs, 'canales', ch, 'duración s', n / fs)


def filtro(x):
    X = np.fft.rfft(x, 2 * len(x))
    f = np.fft.rfftfreq(2 * len(x), 1 / fs)
    g = np.zeros_like(f)
    g[(f >= 50) & (f <= 80)] = 1
    m = (f > 44.5) & (f < 50); g[m] = 0.5 * (1 - np.cos(np.pi * (f[m] - 44.5) / 5.5))
    m = (f > 80) & (f < 89); g[m] = 0.5 * (1 + np.cos(np.pi * (f[m] - 80) / 9))
    return np.fft.irfft(X * g)[:len(x)]


def t20(x, ventana, ruido=False):
    i0 = max(0, int(np.argmax(abs(x))) - int(0.010 * fs))
    y = filtro(x[i0:])
    e = y ** 2
    if ruido:
        e = e - e[-int(1.5 * fs):].mean()
    e = e[:int(ventana * fs)].copy()
    r = int(0.150 * fs)
    e[-r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 4      # rampa sobre la amplitud (cos²) → cos⁴ en energía
    sch = np.cumsum(e[::-1])[::-1]
    sch = np.maximum(sch, 1e-30)
    L = 10 * np.log10(sch / sch[0])
    t = np.arange(len(L)) / fs
    k = (L <= -5) & (L >= -25)
    if not k.any() or L.min() > -25:
        return None
    a, _ = np.polyfit(t[k], L[k], 1)
    return round(float(-60 / a), 2)


res = {}
for nombre, vent, ru in [('13s', 13, False), ('10s', 10, False), ('13s_ruido_restado', 13, True), ('10s_ruido_restado', 10, True)]:
    res[nombre] = [t20(v[c], vent, ru) for c in range(ch)]
    print(nombre, res[nombre])
res['codex_estudio35'] = {'13s': [21.50, 22.35], '10s': [20.38, 20.79], 'G2_estudio40': [26.08, 25.10]}
(OUT / 'v7_mausoleo.json').write_text(json.dumps(res, indent=1, ensure_ascii=False))
