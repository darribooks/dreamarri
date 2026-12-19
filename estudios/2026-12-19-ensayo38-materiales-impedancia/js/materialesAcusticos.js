// Biblioteca de materiales acústicos de Dreamarri · impedancia compleja de superficie.
//
// Módulo ES sin dependencias. Reproduce los modelos de la referencia en Python
// (estudios/…/materiales/modelos.py) y trae precalculadas las tablas por tercio de octava
// (materialesAcusticos.datos.js). Convención temporal e^{+jωt}: una masa es +jωm. Para e^{−iωt}
// conjuga los resultados.
//
//   import * as MA from './materialesAcusticos.js';
//   MA.listarMateriales({ grupo: 'construccion' })      // [{id, nombre, grupo, aplicacion, confianza}]
//   MA.impedancia('lana_roca_40_50', 250)               // ζ = Zs/(ρ0c0) en incidencia normal → {re, im}
//   MA.impedanciaPa('lana_roca_40_50', 250)             // Zs en Pa·s/m
//   MA.reflexion('vidrio_ventana_4mm', 125, Math.PI/4)  // R(f, θ) complejo
//   MA.alfaNormal(id, f), MA.alfaEstadistica(id, f)
//   MA.tablaTercios(id)                                 // tabla precalculada 20 Hz – 20 kHz
//   MA.alfaOctavas(id)                                  // α estadística por octava 63 Hz – 8 kHz
//   MA.dispersion(id, f)                                // coeficiente de dispersión (regla de BRAS por profundidad)
//   MA.incertidumbreFase(id)                            // clase de modelo y error de fase medido en tubo
//
// Un material es {construccion: {capas, fondo, paralelo}} o {ideal: 'rigido'|'absorbente'}; también
// se aceptan construcciones propias con los mismos tipos de capa (ver CAPAS más abajo).

import { DATOS } from './materialesAcusticos.datos.js';

// ------------------------------------------------------------ aire
export function aire(T = 20, P0 = 101325) {
  const Tk = T + 273.15;
  const rho = P0 / (287.058 * Tk);
  const c = 331.3 * Math.sqrt(Tk / 273.15);
  const eta = 1.458e-6 * Tk ** 1.5 / (Tk + 110.4);
  return { rho, c, eta, Pr: 0.71, gamma: 1.4, P0, Z0: rho * c, T };
}
export const AIRE = aire();

// ------------------------------------------------------------ complejos
const C = (re, im = 0) => ({ re, im });
const add = (a, b) => C(a.re + b.re, a.im + b.im);
const sub = (a, b) => C(a.re - b.re, a.im - b.im);
const mul = (a, b) => C(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re);
const scl = (a, s) => C(a.re * s, a.im * s);
const div = (a, b) => { const d = b.re * b.re + b.im * b.im; return C((a.re * b.re + a.im * b.im) / d, (a.im * b.re - a.re * b.im) / d); };
const abs = a => Math.hypot(a.re, a.im);
const J = C(0, 1);
function csqrt(a) {                                   // rama principal (Re ≥ 0), como numpy
  const r = abs(a);
  if (r === 0) return C(0, 0);
  const re = Math.sqrt((r + a.re) / 2);
  const im = Math.sign(a.im || 1) * Math.sqrt(Math.max(0, (r - a.re) / 2));
  return a.im === 0 && a.re < 0 ? C(0, Math.sqrt(-a.re)) : C(re, im);
}
function ctan(z) {                                    // estable para |Im z| grande
  const a = 2 * z.re, b = 2 * z.im;
  if (Math.abs(b) > 40) return C(0, Math.sign(b));
  const den = Math.cos(a) + Math.cosh(b);
  return C(Math.sin(a) / den, Math.sinh(b) / den);
}
const cpow = (x, p) => x ** p;                        // x real > 0

// ------------------------------------------------------------ fluidos equivalentes
// Devuelven {rho, K} complejos (densidad y módulo efectivos del fluido equivalente).
function fluidoMiki(f, sigma, A) {
  const w = 2 * Math.PI * f, X = f / sigma;
  const Zc = scl(C(1 + 0.070 * cpow(X, -0.632), -0.107 * cpow(X, -0.632)), A.Z0);
  const k = scl(C(1 + 0.109 * cpow(X, -0.618), -0.160 * cpow(X, -0.618)), w / A.c);
  return { rho: scl(mul(Zc, k), 1 / w), K: scl(div(Zc, k), w) };
}
function fluidoDB(f, sigma, A) {
  const w = 2 * Math.PI * f, X = A.rho * f / sigma;
  const Zc = scl(C(1 + 0.0571 * cpow(X, -0.754), -0.087 * cpow(X, -0.732)), A.Z0);
  const k = scl(C(1 + 0.0978 * cpow(X, -0.700), -0.189 * cpow(X, -0.595)), w / A.c);
  return { rho: scl(mul(Zc, k), 1 / w), K: scl(div(Zc, k), w) };
}
function fluidoJCA(f, sigma, phi, ai, L, Lp, A) {
  const w = 2 * Math.PI * f, { rho: r0, eta, Pr, gamma: g, P0 } = A;
  const G = csqrt(C(1, 4 * ai * ai * eta * r0 * w / (sigma * sigma * L * L * phi * phi)));
  // ρ = α∞ρ0/φ · (1 + σφ/(jωρ0α∞) · G)
  const t = mul(C(0, -sigma * phi / (w * r0 * ai)), G);
  const rho = scl(add(C(1), t), ai * r0 / phi);
  const Gp = csqrt(C(1, r0 * w * Pr * Lp * Lp / (16 * eta)));
  const u = add(C(1), mul(C(0, -8 * eta / (Lp * Lp * Pr * w * r0)), Gp));
  const K = div(C(g * P0 / phi), sub(C(g), div(C(g - 1), u)));
  return { rho, K };
}
function fluido(capa, f, A) {
  switch (capa.tipo) {
    case 'poroso_miki': return fluidoMiki(f, capa.sigma, A);
    case 'poroso_db': return fluidoDB(f, capa.sigma, A);
    case 'poroso_jca': return fluidoJCA(f, capa.sigma, capa.phi, capa.alfa_inf, capa.Lambda, capa.Lambda_p, A);
    case 'poroso_jca_simple': {
      const phi = capa.phi ?? 0.95, ai = capa.alfa_inf ?? 1;
      const L = Math.sqrt(8 * ai * A.eta / (capa.sigma * phi));
      return fluidoJCA(f, capa.sigma, phi, ai, L, 2 * L, A);
    }
    case 'aire': return { rho: C(A.rho), K: C(A.rho * A.c * A.c) };
    default: throw new Error('capa desconocida: ' + capa.tipo);
  }
}

// ------------------------------------------------------------ láminas
export function zPerforado(f, espesor, diametro, p, A = AIRE) {     // Maa (1998) + interacción
  const w = 2 * Math.PI * f, t = espesor, d = diametro;
  const beta = d * Math.sqrt(w * A.rho / (4 * A.eta));
  const psi = 1 - 1.47 * Math.sqrt(p) + 0.47 * p ** 1.5;
  const r = 32 * A.eta * t / (p * d * d) * (Math.sqrt(1 + beta * beta / 32) + Math.SQRT2 / 32 * beta * d / t);
  const m = A.rho * t / p * (1 + 1 / Math.sqrt(9 + beta * beta / 2) + 0.85 * psi * d / t);
  return C(r, w * m);
}
function zLamina(capa, f, A) {
  const w = 2 * Math.PI * f;
  if (capa.tipo === 'lamina') {
    let z = C((capa.r ?? 0) + (capa.r1 ?? 0) * f / 1000, w * (capa.masa ?? 0));
    if (capa.rigidez) z = add(z, C(0, -capa.rigidez / w));
    return z;
  }
  if (capa.tipo === 'tela') {
    const jwm = C(0, w * capa.masa), R = C(capa.resistencia);
    return div(mul(jwm, R), add(R, jwm));
  }
  if (capa.tipo === 'perforado') return zPerforado(f, capa.espesor, capa.diametro, capa.porosidad, A);
  throw new Error('lámina desconocida: ' + capa.tipo);
}
const LAMINAS = new Set(['lamina', 'tela', 'perforado']);
export const CAPAS = ['poroso_miki', 'poroso_db', 'poroso_jca', 'poroso_jca_simple', 'aire', 'lamina', 'tela', 'perforado'];

// ------------------------------------------------------------ construcción
// Admitancia de superficie Y = v_n/p (m/(Pa·s)) a frecuencia f y ángulo θ (reacción extendida
// en las capas de fluido no particionadas).
export function admitancia(capas, fondo, f, theta = 0, A = AIRE) {
  const w = 2 * Math.PI * f, kx = w / A.c * Math.sin(theta);
  let Y = fondo === 'radiacion' ? C(Math.cos(theta) / A.Z0) : C(0);
  if (fondo !== 'rigido' && fondo !== 'radiacion') throw new Error('fondo desconocido: ' + fondo);
  for (let i = capas.length - 1; i >= 0; i--) {
    const capa = capas[i];
    if (LAMINAS.has(capa.tipo)) { Y = div(Y, add(C(1), mul(zLamina(capa, f, A), Y))); continue; }
    const { rho, K } = fluido(capa, f, A);
    const k = scl(csqrt(div(rho, K)), w);
    const kz = capa.tipo === 'aire' && capa.particionada ? k : csqrt(sub(mul(k, k), C(kx * kx)));
    const Zc = div(scl(rho, w), kz);
    const t = ctan(scl(kz, capa.espesor));
    Y = div(add(div(mul(J, t), Zc), Y), add(C(1), mul(mul(J, Zc), mul(t, Y))));
  }
  return Y;
}
function admitanciaTotal(mat, f, theta, A) {
  const c = mat.construccion ?? mat;
  let Y = admitancia(c.capas, c.fondo, f, theta, A);
  for (const s of c.paralelo ?? []) Y = add(Y, admitancia(s.capas, s.fondo, f, theta, A));
  return Y;
}

// ------------------------------------------------------------ catálogo
const INDICE = new Map(DATOS.materiales.map(m => [m.id, m]));
export const FUENTES = DATOS.fuentes;
export const VERSION = DATOS.version;
export const TERCIOS = { f_nominal: DATOS.materiales[0].tercios.f_nominal, f_centro: DATOS.materiales[0].tercios.f_centro };
export function material(id) {
  if (typeof id === 'object') return id;
  const m = INDICE.get(id);
  if (!m) throw new Error('material desconocido: ' + id);
  return m;
}
export function listarMateriales({ grupo, aplicacion, confianza } = {}) {
  return DATOS.materiales
    .filter(m => (!grupo || m.grupo === grupo) && (!aplicacion || m.aplicacion.includes(aplicacion)) && (!confianza || m.confianza === confianza))
    .map(({ id, nombre, grupo, aplicacion, confianza }) => ({ id, nombre, grupo, aplicacion, confianza }));
}

// ------------------------------------------------------------ magnitudes
export function impedancia(id, f, A = AIRE) {                      // ζ normalizada, θ = 0
  const m = material(id);
  if (m.ideal === 'rigido') return C(1e9, 0);
  if (m.ideal === 'absorbente') return C(1, 0);
  const b = scl(admitanciaTotal(m, f, 0, A), A.Z0);
  return abs(b) > 1e-12 ? div(C(1), b) : C(1e9, 0);
}
export function impedanciaPa(id, f, A = AIRE) { return scl(impedancia(id, f, A), A.Z0); }
export function reflexion(id, f, theta = 0, A = AIRE) {
  const m = material(id);
  if (m.ideal === 'rigido') return C(1, 0);
  const b = m.ideal === 'absorbente' ? C(1) : scl(admitanciaTotal(m, f, theta, A), A.Z0);
  const ct = C(Math.cos(theta));
  return div(sub(ct, b), add(ct, b));
}
export function alfaNormal(id, f, A = AIRE) { const R = reflexion(id, f, 0, A); return 1 - (R.re * R.re + R.im * R.im); }

// Gauss–Legendre de 48 nodos en (0, π/2), los mismos que la referencia.
const GL = (() => {
  const n = 48, x = [], w = [];
  for (let i = 1; i <= n; i++) {
    let z = Math.cos(Math.PI * (i - 0.25) / (n + 0.5)), pp = 0;
    for (let it = 0; it < 100; it++) {
      let p1 = 1, p2 = 0;
      for (let j = 1; j <= n; j++) { const p3 = p2; p2 = p1; p1 = ((2 * j - 1) * z * p2 - (j - 1) * p3) / j; }
      pp = n * (z * p1 - p2) / (z * z - 1);
      const z1 = z; z = z1 - p1 / pp;
      if (Math.abs(z - z1) < 1e-15) break;
    }
    x.push(z); w.push(2 / ((1 - z * z) * pp * pp));
  }
  return x.map((xi, i) => ({ th: (xi + 1) * Math.PI / 4, w: w[i] * Math.PI / 4 }));
})();

export function alfaEstadistica(id, f, A = AIRE) {                 // fórmula de Paris
  const m = material(id);
  if (m.ideal === 'rigido') return 0;
  let s = 0;
  for (const { th, w } of GL) {
    const R = reflexion(m, f, th, A);
    s += (1 - (R.re * R.re + R.im * R.im)) * Math.sin(2 * th) * w;
  }
  return s;
}

// ------------------------------------------------------------ tablas precalculadas
export function tablaTercios(id) { return material(id).tercios; }
export function alfaOctavas(id) { const o = material(id).octavas; return Object.fromEntries(o.f.map((f, i) => [f, o.alfa_est[i]])); }
export function validacion(id) { return material(id).validacion; }

// ------------------------------------------------------------ dispersión e incertidumbre
// s = mín(0,99; máx(0,05; 0,5·√(h·f/343))), h = profundidad característica (m). h = 0 → 0.
export function dispersion(id, f) {
  const h = material(id).profundidad ?? 0;
  if (h <= 0) return 0;
  return Math.min(0.99, Math.max(0.05, 0.5 * Math.sqrt(h * f / 343)));
}
export const CLASES_FASE = DATOS.clases_fase;
export function incertidumbreFase(id) {
  const m = material(id), c = DATOS.clases_fase[m.clase_fase];
  return { clase: m.clase_fase, grados: c.grados, texto: c.texto };
}
