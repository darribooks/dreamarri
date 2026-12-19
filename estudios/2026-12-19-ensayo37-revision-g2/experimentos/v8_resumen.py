"""Revisión · V8 · Tabla resumen: cifra del informe de Codex frente a la recalculada aquí.

Lee los JSON de V1–V7 y escribe resultados/v8_resumen.csv y .json. Columna `metodo`:
  · mismo: mismo dato y mismo procedimiento descrito en el informe (debe coincidir);
  · propio: montaje propio (otras posiciones, celdas o reconstrucción), compara el orden de magnitud
    y el factor de mejora, no la cifra exacta.
Las cifras de Codex se copian de sus informes 34–41 (texto) y de su directividad.json.
"""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import RES

J = {k: json.loads((RES / f'{k}.json').read_text()) for k in
     ['v1_operador', 'v2_escalones', 'v3_caja_rigida', 'v4_paso_por_eje', 'v5_8030c_reserva', 'v6_dos_cortes', 'v7_mausoleo']}
d6 = {(r['orden'], r['ppw']): r for r in J['v1_operador']['dispersion']}
caja = {(tuple(r['banda_hz']), r['puntos']): r for r in J['v3_caja_rigida']['casos']}
esc = J['v2_escalones']['casos']
raw = [abs(c['area_m2'] / 85 - 1) * 100 for c in esc if c['giro'] > 0]
cor = [abs(c['area_ponderada_m2'] / 85 - 1) * 100 for c in esc if c['giro'] > 0]
m4 = J['v4_paso_por_eje']['media']
g = J['v5_8030c_reserva']
filas = [
    # estudio, prueba, unidad, codex_antes, codex_despues, propio_antes, propio_despues, método
    ('35', 'Dispersión máx. a 6 celdas/λ, 7 → 25 puntos', '%', 3.13, 0.39, d6[(2, 6)]['max'], d6[(4, 6)]['max'], 'mismo'),
    ('34–35', 'Área de la caja girada 15–45°, escalones → proyección |n·e|', '% de error', 15.15, 0.95,
     sum(raw) / len(raw), sum(cor) / len(cor), 'propio'),
    ('36', 'Caja rígida 80–290 Hz, fase, 7 → 25 puntos', '°', 12.45, 0.41, caja[((80, 290), 7)]['error_fase_grados'], caja[((80, 290), 25)]['error_fase_grados'], 'propio'),
    ('36', 'Caja rígida 160–580 Hz, fase, 7 → 25 puntos', '°', 42.81, 6.68, caja[((160, 580), 7)]['error_fase_grados'], caja[((160, 580), 25)]['error_fase_grados'], 'propio'),
    ('36', 'Caja rígida 160–580 Hz, nivel, 7 → 25 puntos', 'dB', 3.07, 0.84, caja[((160, 580), 7)]['error_nivel_db'], caja[((160, 580), 25)]['error_nivel_db'], 'propio'),
    ('41', 'Fase entre asientos, sala redondeada → paso por eje', '°', 22.68, 0.39, m4['redondeada']['fase_entre_asientos_grados'], m4['por_eje']['fase_entre_asientos_grados'], 'propio'),
    ('40', '8030C fase en 972 direcciones reservadas, sin fase → orden 2', '°', 43.07, 4.25, g['omni']['fase_grados'], g['orden2_complejo']['fase_grados'], 'mismo'),
    ('37', '8030C nivel en 324 oblicuas, dos cortes → malla 10°', 'dB', 0.86, 0.40, J['v6_dos_cortes']['dos_cortes']['medio_db'], J['v6_dos_cortes']['malla_10']['medio_db'], 'propio'),
]
salida = []
for e, p, u, ca, cd, pa, pd, m in filas:
    salida.append(dict(estudio=e, prueba=p, unidad=u, codex_antes=ca, codex_despues=cd, propio_antes=round(pa, 3), propio_despues=round(pd, 3),
                       factor_codex=round(ca / cd, 1), factor_propio=round(pa / pd, 1), metodo=m))
m7 = J['v7_mausoleo']
extra = dict(mausoleo_T20_63Hz=dict(codex_13s=[21.50, 22.35], propio_13s=m7['13s'], codex_10s=[20.38, 20.79], propio_10s=m7['10s'],
                                    propio_13s_ruido_restado=m7['13s_ruido_restado'], G2_codex=[26.08, 25.10]),
             caja_valles=[dict(banda=list(k[0]), puntos=k[1], valles=v['valles'], falsos=v['falsos']) for k, v in caja.items()],
             paso_por_eje_oyente_sin_interpolar=m4['por_eje_oyente_sin_interpolar'],
             g8030_orden2_reloj_corregido=g['orden2_complejo_reloj_corregido']['fase_grados'],
             g8030_orden3_reloj_corregido=g['orden3_complejo_reloj_corregido']['fase_grados'])
with open(RES / 'v8_resumen.csv', 'w', newline='') as fh:
    wr = csv.DictWriter(fh, fieldnames=list(salida[0])); wr.writeheader(); wr.writerows(salida)
(RES / 'v8_resumen.json').write_text(json.dumps(dict(filas=salida, otros=extra), indent=1, ensure_ascii=False))
for r in salida:
    print(r['estudio'], r['prueba'], '| codex', r['codex_antes'], '→', r['codex_despues'], f"(×{r['factor_codex']})",
          '| propio', r['propio_antes'], '→', r['propio_despues'], f"(×{r['factor_propio']})", r['metodo'])
print(json.dumps(extra, ensure_ascii=False))
