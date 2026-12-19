"""Modelos de impedancia de superficie para la biblioteca de materiales de Dreamarri.

Convención temporal e^{+jωt} (la de Allard y Atalla): una masa tiene reactancia +jωm y un muelle
−j·s/ω. Para pasar a e^{−iωt} basta con conjugar todas las magnitudes complejas.

Una construcción es una lista de capas desde la sala hacia el fondo, más un fondo:
  · fondo 'rigido'     — pared rígida;
  · fondo 'radiacion'  — aire libre detrás (lo transmitido se cuenta como absorbido: ventanas).
Tipos de capa:
  · 'poroso_miki'  espesor [m], sigma [Pa·s/m²]                         (Miki 1990)
  · 'poroso_db'    espesor, sigma                                       (Delany y Bazley 1970)
  · 'poroso_jca'   espesor, sigma, phi, alfa_inf, Lambda [m], Lambda_p [m] (Johnson–Champoux–Allard)
  · 'poroso_jca_simple' espesor, sigma, phi (0,95), alfa_inf (1): JCA con longitudes
                   características deducidas de σ (Λ = √(8·α∞·η/(σ·φ)), Λ' = 2Λ). Pasivo en todo el
                   rango; se usa para capas ajustadas (superficies duras, moquetas, espumas finas),
                   donde Miki sale de su intervalo de validez y deja de ser pasivo.
  · 'aire'         espesor, particionada (bool: cámara con tabiques → reacción local)
  · 'lamina'       masa [kg/m²], r [Pa·s/m], r1 [Pa·s/m a 1 kHz, crece ∝ f], rigidez [Pa/m]
                   Z = r + r1·f/1000 + jωm + rigidez/(jω)
  · 'tela'         masa [kg/m²], resistencia [Pa·s/m]: lámina porosa flexible,
                   Z = jωm·R/(R + jωm)
  · 'perforado'    espesor [m], diametro [m], porosidad [–] (Maa 1998 con corrección de
                   extremo por interacción entre orificios)
Las capas de fluido (porosas y aire no particionado) propagan con incidencia oblicua (reacción
extendida). Láminas, telas y perforados son impedancias en serie independientes del ángulo.

Un material puede llevar además 'paralelo': lista de construcciones {capas, fondo} cuyas admitancias
se suman a la principal (caminos en paralelo). Se usa para la absorción propia de la superficie de
un elemento que vibra (poros de la placa, pintura, juntas y marcos), que el modelo de masa no da.
"""
import numpy as np

# ---------------------------------------------------------------- aire
def aire(T=20.0, P0=101325.0, HR=50.0):
    """Propiedades del aire seco a T °C (la humedad solo se usa aparte, para la atenuación)."""
    Tk = T + 273.15
    rho = P0 / (287.058 * Tk)
    c = 331.3 * np.sqrt(Tk / 273.15)
    eta = 1.458e-6 * Tk ** 1.5 / (Tk + 110.4)          # Sutherland
    return dict(rho=rho, c=c, eta=eta, Pr=0.71, gamma=1.4, P0=P0, Z0=rho * c, T=T)


AIRE = aire()


# ---------------------------------------------------------------- fluidos equivalentes
def fluido_miki(f, sigma, A=AIRE):
    w = 2 * np.pi * f
    X = f / sigma
    Zc = A['Z0'] * (1 + 0.070 * X ** -0.632 - 1j * 0.107 * X ** -0.632)
    k = w / A['c'] * (1 + 0.109 * X ** -0.618 - 1j * 0.160 * X ** -0.618)
    return Zc * k / w, Zc / k * w          # ρ_eq, K_eq   (Zc = √(ρK), k = ω√(ρ/K))


def fluido_db(f, sigma, A=AIRE):
    w = 2 * np.pi * f
    X = A['rho'] * f / sigma
    Zc = A['Z0'] * (1 + 0.0571 * X ** -0.754 - 1j * 0.087 * X ** -0.732)
    k = w / A['c'] * (1 + 0.0978 * X ** -0.700 - 1j * 0.189 * X ** -0.595)
    return Zc * k / w, Zc / k * w


def fluido_jca(f, sigma, phi, alfa_inf, Lambda, Lambda_p, A=AIRE):
    w = 2 * np.pi * f
    rho0, eta, Pr, g, P0 = A['rho'], A['eta'], A['Pr'], A['gamma'], A['P0']
    G = np.sqrt(1 + 4j * alfa_inf ** 2 * eta * rho0 * w / (sigma ** 2 * Lambda ** 2 * phi ** 2))
    rho = alfa_inf * rho0 / phi * (1 + sigma * phi / (1j * w * rho0 * alfa_inf) * G)
    Gp = np.sqrt(1 + 1j * rho0 * w * Pr * Lambda_p ** 2 / (16 * eta))
    K = g * P0 / phi / (g - (g - 1) / (1 + 8 * eta / (1j * Lambda_p ** 2 * Pr * w * rho0) * Gp))
    return rho, K


def fluido(capa, f, A=AIRE):
    t = capa['tipo']
    if t == 'poroso_miki':
        return fluido_miki(f, capa['sigma'], A)
    if t == 'poroso_db':
        return fluido_db(f, capa['sigma'], A)
    if t == 'poroso_jca':
        return fluido_jca(f, capa['sigma'], capa['phi'], capa['alfa_inf'], capa['Lambda'], capa['Lambda_p'], A)
    if t == 'poroso_jca_simple':
        phi, ai = capa.get('phi', 0.95), capa.get('alfa_inf', 1.0)
        L = np.sqrt(8 * ai * A['eta'] / (capa['sigma'] * phi))
        return fluido_jca(f, capa['sigma'], phi, ai, L, 2 * L, A)
    if t == 'aire':
        return A['rho'] + 0j * f, A['rho'] * A['c'] ** 2 + 0j * f
    raise ValueError(t)


# ---------------------------------------------------------------- láminas
def z_perforado(f, espesor, diametro, porosidad, A=AIRE):
    """Maa (1998) para orificios circulares; el término de extremo 0,85·d se multiplica por
    (1 − 1,47√p + 0,47 p^1,5) para la interacción entre orificios (Ingard; Allard y Atalla)."""
    w = 2 * np.pi * f
    t, d, p = espesor, diametro, porosidad
    rho0, eta = A['rho'], A['eta']
    beta = d * np.sqrt(w * rho0 / (4 * eta))
    psi = 1 - 1.47 * np.sqrt(p) + 0.47 * p ** 1.5
    r = 32 * eta * t / (p * d ** 2) * (np.sqrt(1 + beta ** 2 / 32) + np.sqrt(2) / 32 * beta * d / t)
    m = rho0 * t / p * (1 + 1 / np.sqrt(9 + beta ** 2 / 2) + 0.85 * psi * d / t)
    return r + 1j * w * m


def z_lamina(capa, f, A=AIRE):
    w = 2 * np.pi * f
    t = capa['tipo']
    if t == 'lamina':
        z = capa.get('r', 0.0) + capa.get('r1', 0.0) * f / 1000 + 1j * w * capa.get('masa', 0.0)
        if capa.get('rigidez', 0.0):
            z = z + capa['rigidez'] / (1j * w)
        return z
    if t == 'tela':
        m, R = capa['masa'], capa['resistencia']
        return 1j * w * m * R / (R + 1j * w * m)
    if t == 'perforado':
        return z_perforado(f, capa['espesor'], capa['diametro'], capa['porosidad'], A)
    raise ValueError(t)


LAMINAS = ('lamina', 'tela', 'perforado')


# ---------------------------------------------------------------- construcción
def admitancia(capas, fondo, f, theta, A=AIRE):
    """Admitancia de superficie Y = v_n/p (m/(Pa·s)) para frecuencias f (F,) y ángulos theta (Θ,).
    Devuelve (F, Θ)."""
    f = np.asarray(f, float)[:, None]
    th = np.asarray(theta, float)[None, :]
    w = 2 * np.pi * f
    kx = w / A['c'] * np.sin(th)
    if fondo == 'rigido':
        Y = np.zeros(np.broadcast(f, th).shape, complex)
    elif fondo == 'radiacion':
        Y = np.cos(th) / A['Z0'] + 0j * f
    else:
        raise ValueError(fondo)
    for capa in reversed(capas):
        if capa['tipo'] in LAMINAS:
            Z = z_lamina(capa, f, A)
            Y = Y / (1 + Z * Y)
            continue
        rho, K = fluido(capa, f, A)
        k = w * np.sqrt(rho / K)
        if capa['tipo'] == 'aire' and capa.get('particionada', False):
            kz = k + 0 * kx
        else:
            kz = np.sqrt(k ** 2 - kx ** 2)
        Zc = w * rho / kz
        t = tan_c(kz * capa['espesor'])
        Y = (1j * t / Zc + Y) / (1 + 1j * Zc * t * Y)
    return Y


def tan_c(z):
    """tan complejo estable para capas gruesas con mucha pérdida (|Im z| grande → ±j)."""
    a, b = 2 * np.real(z), 2 * np.imag(z)
    grande = np.abs(b) > 40
    bb = np.where(grande, 0.0, b)
    den = np.cos(a) + np.cosh(bb)
    t = (np.sin(a) + 1j * np.sinh(bb)) / den
    return np.where(grande, 1j * np.sign(b), t)


_GL_X, _GL_W = np.polynomial.legendre.leggauss(48)
THETA_GL = (_GL_X + 1) * np.pi / 4               # nodos en (0, π/2)
PESO_GL = _GL_W * np.pi / 4


def respuesta(mat, f, A=AIRE):
    """Para un material ya resuelto (capas numéricas): impedancia normalizada ζ en incidencia
    normal, reflexión R0, absorción normal α0 y absorción estadística (fórmula de Paris)."""
    f = np.atleast_1d(np.asarray(f, float))
    if mat.get('ideal') == 'rigido':
        z = np.full(f.shape, 1e9 + 0j)
        return dict(zeta=z, R0=np.ones_like(z), alfa0=np.zeros_like(f), alfa_est=np.zeros_like(f))
    if mat.get('ideal') == 'absorbente':
        z = np.ones(f.shape, complex)
        c = np.cos(THETA_GL)
        a_est = float(((4 * c / (1 + c) ** 2) * np.sin(2 * THETA_GL) * PESO_GL).sum())   # 8(1,5 − 2 ln 2)
        return dict(zeta=z, R0=np.zeros_like(z), alfa0=np.ones_like(f), alfa_est=np.full(f.shape, a_est))
    th = np.r_[0.0, THETA_GL]
    Y = admitancia_total(mat, f, th, A)
    beta = A['Z0'] * Y                                # admitancia normalizada
    cth = np.cos(th)[None, :]
    R = (cth - beta) / (cth + beta)
    alfa = 1 - np.abs(R) ** 2
    alfa_est = (alfa[:, 1:] * np.sin(2 * THETA_GL)[None, :] * PESO_GL[None, :]).sum(1)
    with np.errstate(divide='ignore', invalid='ignore'):
        zeta = np.where(np.abs(beta[:, 0]) > 1e-12, 1 / beta[:, 0], 1e9 + 0j)
    return dict(zeta=zeta, R0=R[:, 0], alfa0=alfa[:, 0], alfa_est=alfa_est)


def admitancia_total(mat, f, theta, A=AIRE):
    Y = admitancia(mat['capas'], mat['fondo'], f, theta, A)
    for sup in mat.get('paralelo', []):
        Y = Y + admitancia(sup['capas'], sup['fondo'], f, theta, A)
    return Y


def reflexion(mat, f, theta, A=AIRE):
    """Coeficiente de reflexión complejo para incidencia oblicua (reacción extendida donde aplica)."""
    Y = admitancia_total(mat, f, np.atleast_1d(theta), A)
    cth = np.cos(np.atleast_1d(theta))[None, :]
    beta = A['Z0'] * Y
    return (cth - beta) / (cth + beta)


# ---------------------------------------------------------------- bandas
def tercios(fmin=20, fmax=20000):
    k = np.arange(-17, 14)
    fc = 1000 * 10 ** (k / 10)
    nominal = [20, 25, 31.5, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250,
               1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500, 16000, 20000]
    sel = (np.array(nominal) >= fmin) & (np.array(nominal) <= fmax)
    return fc[sel], [nominal[i] for i in np.nonzero(sel)[0]]


OCTAVAS = [63, 125, 250, 500, 1000, 2000, 4000, 8000]


def media_banda(mat, fc, ancho_oct, n=7, A=AIRE):
    """α estadística y normal promediadas en la banda (n puntos log-espaciados)."""
    out0, oute = [], []
    for f in np.atleast_1d(fc):
        ff = f * 2 ** (np.linspace(-0.5, 0.5, n) * ancho_oct)
        r = respuesta(mat, ff, A)
        out0.append(r['alfa0'].mean()); oute.append(r['alfa_est'].mean())
    return np.array(out0), np.array(oute)


def octavas_desde_tercios(alfa_tercios, nominal):
    """Media de los tres tercios de cada octava (63 Hz – 8 kHz)."""
    idx = {n: i for i, n in enumerate(nominal)}
    vecinos = {63: (50, 63, 80), 125: (100, 125, 160), 250: (200, 250, 315), 500: (400, 500, 630),
               1000: (800, 1000, 1250), 2000: (1600, 2000, 2500), 4000: (3150, 4000, 5000), 8000: (6300, 8000, 10000)}
    return {o: float(np.mean([alfa_tercios[idx[v]] for v in vecinos[o]])) for o in OCTAVAS}


# ---------------------------------------------------------------- dispersión
def dispersion(f, h, A=AIRE):
    """Coeficiente de dispersión por la regla de BRAS: s = mín(0,99; máx(0,05; 0,5·√(h·f/c))).
    Con h = 0 (superficie ideal) devuelve 0. c fijo en 343 m/s, como en BRAS."""
    f = np.asarray(f, float)
    if h <= 0:
        return np.zeros_like(f)
    return np.clip(0.5 * np.sqrt(h * f / 343.0), 0.05, 0.99)
