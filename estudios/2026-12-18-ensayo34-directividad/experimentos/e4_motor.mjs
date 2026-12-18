// E4 · Comprueba la implementación JS contra Python y mide el coste por trayectoria.
import { readFileSync, writeFileSync } from 'node:fs';
import { DirectividadSH, orientacion, aLocal } from '../motor/directividadSH.mjs';
const tmp = new URL('../tmp/', import.meta.url), out = {};
const carga = n => JSON.parse(readFileSync(new URL(n, tmp)));
for (const [nombre, N] of [['tercios', 6], ['tercios', 10], ['tercios', 14], ['doceavos', 10], ['doceavos', 14], ['bins', 10]]) {
  const d = carga(`coef_${nombre}_N${N}.json`);
  const D = new DirectividadSH(d);
  const re = new Float64Array(D.F), im = new Float64Array(D.F);
  // 1. Coincidencia con Python (float32 en coeficientes)
  let err = 0, nor = 0;
  d.control.dirs.forEach((u, i) => {
    D.evaluar(u[0], u[1], u[2], re, im);
    for (let k = 0; k < D.F; k++) {
      err = Math.max(err, Math.hypot(re[k] - d.control.re[i][k], im[k] - d.control.im[i][k]));
      nor = Math.max(nor, Math.hypot(d.control.re[i][k], d.control.im[i][k]));
    }
  });
  // 2. Coste: trayectorias con orientación del altavoz (giro hacia el oyente) incluida
  const R = orientacion(0.52, -0.1, 0);
  const dirs = Array.from({ length: 2000 }, (_, i) => {
    const z = 1 - 2 * (i + 0.5) / 2000, r = Math.sqrt(1 - z * z), a = i * 2.399963;
    return [r * Math.cos(a), r * Math.sin(a), z];
  });
  for (let i = 0; i < 200; i++) { const l = aLocal(R, dirs[i]); D.evaluar(l[0], l[1], l[2], re, im); }
  const t0 = process.hrtime.bigint();
  for (const g of dirs) { const l = aLocal(R, g); D.evaluar(l[0], l[1], l[2], re, im); }
  const us = Number(process.hrtime.bigint() - t0) / 1e3 / dirs.length;
  out[`${nombre}_N${N}`] = { frecuencias: D.F, armonicos: D.Q, error_relativo_max: +(err / nor).toExponential(2),
    microsegundos_por_trayectoria: +us.toFixed(1), kb_por_altavoz: +(D.bytes() / 1024).toFixed(1),
    ms_para_200_trayectorias: +(us * 200 / 1000).toFixed(2), ms_para_2000_trayectorias: +(us * 2000 / 1000).toFixed(1) };
}
writeFileSync(new URL('../resultados/e4_motor.json', import.meta.url), JSON.stringify(out, null, 1));
console.table(out);
