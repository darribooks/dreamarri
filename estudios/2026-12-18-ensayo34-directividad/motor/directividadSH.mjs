// Ensayo 34 · Directividad compleja por armónicos esféricos reales para el motor de Dreamarri.
// Código propio, sin dependencias. Convención de ejes del altavoz: x delante, y izquierda, z arriba.
// Armónicos reales ortonormales: Y_nm = sqrt(2) N_nm P_n^|m|(cos θ) cos(mφ) si m > 0,
// sqrt(2) N_nm P_n^|m|(cos θ) sen(|m|φ) si m < 0 y N_n0 P_n(cos θ) si m = 0 (sin fase de Condon-Shortley).

const C = 343.0;

/** Rellena `out` con los (N+1)² armónicos reales en la dirección unitaria (x, y, z). */
export function armonicos(N, x, y, z, out) {
  const ct = Math.max(-1, Math.min(1, z));
  const st = Math.sqrt(Math.max(0, 1 - ct * ct));
  const phi = Math.atan2(y, x);
  // P_m^m sin fase de Condon-Shortley, y recurrencia en n.
  let pmm = 1;
  for (let m = 0; m <= N; m++) {
    if (m > 0) pmm *= (2 * m - 1) * st;
    const cm = Math.cos(m * phi), sm = Math.sin(m * phi);
    let a = 0, b = pmm;                       // P_{n-2}, P_{n-1}
    for (let n = m; n <= N; n++) {
      let p;
      if (n === m) p = pmm;
      else if (n === m + 1) p = ct * (2 * m + 1) * pmm;
      else p = (ct * (2 * n - 1) * b - (n + m - 1) * a) / (n - m);
      if (n > m) { a = b; b = p; }
      const k = norma(n, m) * p;
      const base = n * n + n;
      if (m === 0) out[base] = k;
      else { out[base + m] = Math.SQRT2 * k * cm; out[base - m] = Math.SQRT2 * k * sm; }
    }
  }
  return out;
}

const cacheNorma = new Map();
function norma(n, m) {
  const key = n * 1024 + m;
  let v = cacheNorma.get(key);
  if (v === undefined) {
    let r = (2 * n + 1) / (4 * Math.PI);
    for (let i = n - m + 1; i <= n + m; i++) r /= i;
    v = Math.sqrt(r);
    cacheNorma.set(key, v);
  }
  return v;
}

/** Matriz de orientación del altavoz: columnas delante, izquierda, arriba en coordenadas del mundo. */
export function orientacion(yaw, pitch, roll = 0) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  const f = [cy * cp, sy * cp, sp];
  let l = [-sy, cy, 0];
  let u = [f[1] * l[2] - f[2] * l[1], f[2] * l[0] - f[0] * l[2], f[0] * l[1] - f[1] * l[0]];
  if (roll) {
    const cr = Math.cos(roll), sr = Math.sin(roll);
    const l2 = l.map((v, i) => cr * v + sr * u[i]), u2 = u.map((v, i) => cr * v - sr * l[i]);
    l = l2; u = u2;
  }
  return [f, l, u];
}

/** Dirección del mundo → ejes del altavoz (producto por la traspuesta). */
export function aLocal(R, d) {
  return [R[0][0] * d[0] + R[0][1] * d[1] + R[0][2] * d[2],
          R[1][0] * d[0] + R[1][1] * d[1] + R[1][2] * d[2],
          R[2][0] * d[0] + R[2][1] * d[1] + R[2][2] * d[2]];
}

export class DirectividadSH {
  /**
   * @param {{orden:number, frecuencias:Float64Array|number[], re:Float32Array, im:Float32Array,
   *          centro?:number[]}} d  Coeficientes en orden [frecuencia][armónico], referidos al centro.
   */
  constructor(d) {
    this.N = d.orden;
    this.Q = (d.orden + 1) ** 2;
    this.f = Float64Array.from(d.frecuencias);
    this.F = this.f.length;
    this.re = Float32Array.from(d.re);
    this.im = Float32Array.from(d.im);
    this.c = d.centro ?? [0, 0, 0];
    this.y = new Float64Array(this.Q);
    if (this.re.length !== this.F * this.Q) throw RangeError('Coeficientes incompletos');
  }
  /** Presión compleja relativa al eje en la dirección local (x, y, z) para todas las frecuencias. */
  evaluar(x, y, z, outRe, outIm) {
    const Y = armonicos(this.N, x, y, z, this.y);
    const { re, im, Q, F, f } = this;
    const proy = x * this.c[0] + y * this.c[1] + z * this.c[2];
    for (let k = 0, o = 0; k < F; k++, o += Q) {
      let a = 0, b = 0;
      for (let q = 0; q < Q; q++) { a += re[o + q] * Y[q]; b += im[o + q] * Y[q]; }
      // vuelve del centro acústico al origen de medida: e^{+j k r̂·c}
      const ph = 2 * Math.PI * f[k] / C * proy, cp = Math.cos(ph), sp = Math.sin(ph);
      outRe[k] = a * cp - b * sp;
      outIm[k] = a * sp + b * cp;
    }
  }
  bytes() { return (this.re.byteLength + this.im.byteLength + this.f.byteLength); }
}
