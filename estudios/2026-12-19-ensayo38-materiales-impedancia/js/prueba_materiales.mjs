// Prueba del módulo JS frente a las tablas de la referencia Python.
// Uso: node prueba_materiales.mjs   (con materialesAcusticos.datos.js en la misma carpeta)
import * as MA from './materialesAcusticos.js';
import { DATOS } from './materialesAcusticos.datos.js';
import assert from 'node:assert/strict';

let peorZ = 0, peorA = 0, peorA0 = 0, n = 0, quien = '';
for (const m of DATOS.materiales) {
  const t = m.tercios;
  t.f_centro.forEach((f, i) => {
    const z = MA.impedancia(m.id, f);
    const zr = { re: t.zeta_re[i], im: t.zeta_im[i] };
    const ez = Math.hypot(z.re - zr.re, z.im - zr.im) / Math.max(1, Math.hypot(zr.re, zr.im));
    const ea = Math.abs(MA.alfaEstadistica(m.id, f) - t.alfa_est[i]);
    const e0 = Math.abs(MA.alfaNormal(m.id, f) - t.alfa0[i]);
    if (ez > peorZ) { peorZ = ez; quien = `${m.id} @ ${t.f_nominal[i]} Hz`; }
    peorA = Math.max(peorA, ea); peorA0 = Math.max(peorA0, e0); n++;
  });
}
console.log(`materiales: ${DATOS.materiales.length}, puntos: ${n}`);
console.log(`ζ: mayor error relativo ${peorZ.toExponential(2)} (${quien})`);
console.log(`α estadística: mayor diferencia ${peorA.toExponential(2)}; α normal: ${peorA0.toExponential(2)}`);
assert.ok(peorZ < 1e-5 && peorA < 1e-5 && peorA0 < 1e-5, 'el módulo JS no reproduce la referencia');

// Dispersión frente a la tabla
let peorS = 0;
for (const m of DATOS.materiales) m.tercios.f_centro.forEach((f, i) => { peorS = Math.max(peorS, Math.abs(MA.dispersion(m.id, f) - m.tercios.dispersion[i])); });
console.log(`dispersión: mayor diferencia ${peorS.toExponential(2)}`);
assert.ok(peorS < 1e-4, 'la dispersión del módulo JS no reproduce la tabla');
console.log('fase de melamina_50_jca:', MA.incertidumbreFase('melamina_50_jca'));

// Pasividad en una rejilla densa y ángulos oblicuos
let minRe = Infinity, maxR = 0;
for (const m of DATOS.materiales) {
  if (m.ideal) continue;
  for (let k = 0; k <= 200; k++) {
    const f = 10 * 2000 ** (k / 200);
    minRe = Math.min(minRe, MA.impedancia(m.id, f).re);
    for (const th of [0, 0.5, 1.0, 1.4, 1.55]) { const R = MA.reflexion(m.id, f, th); maxR = Math.max(maxR, Math.hypot(R.re, R.im)); }
  }
}
console.log(`pasividad: Re ζ mínima ${minRe.toFixed(4)}, |R| máxima ${maxR.toFixed(6)}`);
assert.ok(minRe >= 0 && maxR <= 1 + 1e-9, 'material no pasivo');

// Ejemplos de uso
console.log('construcción:', MA.listarMateriales({ grupo: 'construccion' }).length, 'materiales; acústica:', MA.listarMateriales({ grupo: 'acustica' }).length);
const z = MA.impedanciaPa('lana_roca_40_50', 250);
console.log('lana de roca 40 kg/m³ 50 mm a 250 Hz: Zs =', z.re.toFixed(1), (z.im >= 0 ? '+' : '−'), Math.abs(z.im).toFixed(1), 'j Pa·s/m');
console.log('α por octavas del tabique de placa de yeso:', MA.alfaOctavas('placa_yeso_tabique'));
console.log('todo correcto');
