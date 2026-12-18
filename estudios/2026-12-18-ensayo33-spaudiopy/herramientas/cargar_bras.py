"""Carga la directividad MPS de BRAS (Genelec 8020c, rejilla 1x1 grados, sistema «front pole»).

Front pole (documentación BRAS, sección 2.2): T (theta) es el ángulo desde el eje del altavoz
(+x, T=0 delante, T=180 detrás); P (phi) gira en el plano frontal y/z (P=0 hacia +z, arriba;
P=90 hacia +y). Origen: punto del frontal a medio camino entre el borde exterior del woofer y
el tweeter. Micrófono a 2 m. Valores complejos en Pa por tercio de octava, 20 Hz a 20 kHz.
"""
import numpy as np

def cargar(path):
    freqs, nombres, filas = None, [], []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith('f in Hz'):
                freqs = np.array([float(x) for x in line.split(',')[1:] if x.strip()])
                continue
            parts = [p.strip() for p in line.split(',') if p.strip()]
            nombres.append(parts[0])
            filas.append([complex(p.replace(' ', '').replace('i', 'j')) for p in parts[1:]])
    H = np.array(filas)
    P = np.array([int(n[1:4]) for n in nombres], float)
    T = np.array([int(n[5:8]) for n in nombres], float)
    # El CSV publicado repite el bloque entero dos veces: se queda la primera aparición.
    _, primera = np.unique(np.char.add(P.astype(int).astype(str), np.char.add('_', T.astype(int).astype(str))), return_index=True)
    primera = np.sort(primera)
    return freqs, P[primera], T[primera], H[primera]

def direcciones(P, T):
    """Vectores unitarios (x = eje del altavoz, z = arriba)."""
    p, t = np.deg2rad(P), np.deg2rad(T)
    return np.stack([np.cos(t), np.sin(t) * np.sin(p), np.sin(t) * np.cos(p)], axis=1)
