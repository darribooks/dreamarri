"""Ensayo 34 · utilidades comunes (código propio).

Datos (no se distribuyen): Genelec 8030C, Stärz, Budnik y Blau, Jade Hochschule, CC BY 4.0,
doi:10.5281/zenodo.21486919 (rejilla de 5°, 72 × 37 direcciones, 44,1 kHz).
Genelec 8020c, BRAS (Aspöck et al., TU Berlín / RWTH), CC BY-SA 4.0: subconjunto con los cuatro
meridianos del sistema «front pole» y parches fuera de ellos.
"""
import numpy as np
from pathlib import Path
from scipy.special import sph_harm_y

DATOS = Path(__file__).resolve().parent / 'datos'
FS = 44100
C = 343.0
NFFT = 2048
TERCIOS = np.array([250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150,
                    4000, 5000, 6300, 8000, 10000, 12500, 16000], float)


def bins(hz, n=NFFT, fs=FS):
    f = np.fft.rfftfreq(n, 1 / fs)
    k = np.array([np.argmin(abs(f - h)) for h in np.atleast_1d(hz)])
    return k, f[k]


# ---------- direcciones ----------
def vec(az, el):
    """az, el en radianes. x delante, y izquierda, z arriba."""
    return np.stack([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)], -1)


def front_pole(v):
    """T: ángulo desde el eje (0 delante). P: giro en el plano frontal (0 arriba, 90 hacia +y)."""
    T = np.degrees(np.arccos(np.clip(v[..., 0], -1, 1)))
    P = np.degrees(np.arctan2(v[..., 1], v[..., 2])) % 360
    return T, P


def from_front_pole(T, P):
    t, p = np.radians(T), np.radians(P)
    return np.stack([np.cos(t), np.sin(t) * np.sin(p), np.sin(t) * np.cos(p)], -1)


# ---------- armónicos esféricos reales ortonormales ----------
def sh_matriz(v, N):
    """Matriz (direcciones, (N+1)^2) de armónicos reales ortonormales."""
    pol = np.arccos(np.clip(v[..., 2], -1, 1))
    azi = np.arctan2(v[..., 1], v[..., 0])
    cols = []
    for n in range(N + 1):
        for m in range(-n, n + 1):
            y = sph_harm_y(n, abs(m), pol, azi)
            if m < 0:
                cols.append(np.sqrt(2) * (-1) ** m * y.imag)
            elif m == 0:
                cols.append(y.real)
            else:
                cols.append(np.sqrt(2) * (-1) ** m * y.real)
    return np.stack(cols, -1)


def ajuste_sh(Y, H, w=None, lam=1e-3):
    """Mínimos cuadrados ponderados con Tikhonov creciente con el orden. H: (dir, frec)."""
    if w is None:
        w = np.ones(len(Y))
    nq = Y.shape[1]
    N = int(round(np.sqrt(nq))) - 1
    orden = np.concatenate([[n] * (2 * n + 1) for n in range(N + 1)])
    R = lam * np.diag(1 + orden * (orden + 1.0))
    A = (Y * w[:, None]).T @ Y
    escala = np.trace(A) / nq
    return np.linalg.solve(A + escala * R, (Y * w[:, None]).T @ H)


# ---------- centro acústico ----------
def trasladar(H, v, f, c):
    """Expresa la presión respecto de un origen desplazado a c (m): elimina la fase de campo lejano."""
    k = 2 * np.pi * f / C
    return H * np.exp(-1j * k[None, :] * (v @ c)[:, None])


def restaurar(H, v, f, c):
    k = 2 * np.pi * f / C
    return H * np.exp(1j * k[None, :] * (v @ c)[:, None])


# ---------- métricas ----------
def db(x):
    return 20 * np.log10(np.maximum(abs(x), 1e-12))


def metricas(pred, true, w=None, umbral=-20.0):
    """Por frecuencia (columnas). Error complejo normalizado y, donde el nivel supera el umbral
    respecto del eje, error medio de nivel (dB) y de fase (grados)."""
    if w is None:
        w = np.ones(true.shape[0])
    W = w[:, None]
    nmse = (W * abs(pred - true) ** 2).sum(0) / (W * abs(true) ** 2).sum(0)
    m = db(true) > umbral
    Wm = W * m
    lev = (Wm * abs(db(pred) - db(true))).sum(0) / Wm.sum(0)
    fas = (Wm * abs(np.angle(pred * np.conj(true), deg=True))).sum(0) / Wm.sum(0)
    return dict(nmse_db=10 * np.log10(np.maximum(nmse, 1e-12)), nivel=lev, fase=fas)


# ---------- datos ----------
def carga_8030c(n=NFFT, corregir=False):
    """Devuelve direcciones medidas (lado izquierdo + simétrico), índices y espectros complejos
    normalizados al eje. Ventana de n muestras con fundido coseno en el último cuarto."""
    g = np.load(DATOS / '8030C.npy', mmap_mode='r')
    y = np.asarray(g[:, :, :n], dtype=float)
    fade = np.ones(n)
    q = n // 4
    fade[-q:] = np.cos(np.linspace(0, np.pi / 2, q)) ** 2
    y = y * fade
    H = np.fft.rfft(y, axis=-1)
    a = np.arange(72) * 5.0
    e = np.arange(37) * 5.0 - 90
    A, E = np.meshgrid(a, e, indexing='ij')
    if corregir:   # desfase de reloj por anillo de elevación estimado en E0
        d = np.load(Path(__file__).resolve().parent / 'resultados' / 'e0_desfase_anillo.npy')
        f = np.fft.rfftfreq(n, 1 / FS)
        H = H * np.exp(2j * np.pi * f[None, None, :] * d[None, :, None])
    ref = H[0, 18]
    H = H / ref
    return np.radians(A), np.radians(E), H, ref


def carga_8020c(n=4096):
    z = np.load(DATOS / 'BRAS-8020-RS5.npz')
    idx, ir = z['index'], z['ir'].astype(float)
    T, P = np.divmod(idx, 360)
    H = np.fft.rfft(ir, n=n, axis=-1)
    eje = np.where(idx == 0)[0][0]
    H = H / H[eje]
    return T.astype(float), P.astype(float), H
