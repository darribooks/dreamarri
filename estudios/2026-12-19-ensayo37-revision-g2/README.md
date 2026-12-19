# Ensayo 37 · Revisión independiente de los estudios 34–41 de G2

**Pregunta.** ¿Se sostienen las cifras de los informes 34–41 de Codex cuando se recalculan con código
propio, sin usar el suyo?

**Respuesta corta.** Sí, en todo lo que se ha podido comprobar. Hay dos coincidencias exactas,
cinco montajes propios que reproducen el factor de mejora con un margen del 16 % como máximo, y un
estimador de reverberación reproducido al centésimo. La revisión deja además tres hallazgos nuevos.
El más importante es que, con el paso por eje, el error que queda depende sobre todo de dónde se
coloca al oyente dentro de la malla.

![Resumen](resultados/ensayo37.png)

Figura: (a) factor de mejora antes/después de cada prueba según el informe de Codex (círculo) y
según el recálculo (rombo). Las filas con * usan el mismo dato y el mismo procedimiento; las demás,
un montaje propio (otras celdas, posiciones o reconstrucción). (b) Error de fase del Genelec 8030C en
972 direcciones reservadas: sin fase, con el modelo complejo de orden 2 (estudio 40), con el reloj
por anillo del ensayo 34 corregido y con orden 3. (c) Cuatro cajas rígidas, operador de 25 puntos,
80–290 Hz: sala redondeada a celdas enteras, paso por eje con el oyente en el centro de su celda y
paso por eje con el oyente en la celda más cercana, sin interpolar (un punto por caja; barra =
mediana).

## Qué se comprobó

| Estudio | Prueba | Codex antes → después | Recálculo antes → después | Método |
|---|---|---|---|---|
| 35 | Dispersión máx. a 6 celdas/λ, 7 → 25 puntos | 3,13 → 0,39 % | 3,13 → 0,39 % | mismo |
| 34–35 | Área de la caja girada 15–45°, escalones → proyección \|n·e\| | 15,15 → 0,95 % | 17,9 → 1,25 % | propio |
| 36 | Caja rígida 80–290 Hz, fase, 7 → 25 puntos | 12,45 → 0,41° | 15,55 → 0,58° | propio |
| 36 | Caja rígida 160–580 Hz, fase, 7 → 25 puntos | 42,81 → 6,68° | 41,70 → 6,45° | propio |
| 36 | Caja rígida 160–580 Hz, nivel, 7 → 25 puntos | 3,07 → 0,84 dB | 3,14 → 0,74 dB | propio |
| 41 | Fase entre asientos, sala redondeada → paso por eje | 22,68 → 0,39° | 27,57 → 0,52° | propio |
| 40 | 8030C, fase en 972 direcciones reservadas, sin fase → orden 2 | 43,07 → 4,25° | 43,07 → 4,25° | mismo |
| 37 | 8030C, nivel en 324 oblicuas, dos cortes → malla de 10° | 0,86 → 0,40 dB | 0,57 → 0,26 dB | propio |

La tabla completa, con los factores, está en `resultados/v8_resumen.csv`.

Otras comprobaciones:

- **Estabilidad del operador de 25 puntos (35–36).** El símbolo vale como máximo 12 en toda la zona
  de Brillouin, de modo que λ²·12 = 4 queda justo en el límite estable con λ² = 1/3. La identidad
  Σ Sᵢ² − S²/3 = Σ (Sᵢ − S/3)² se cumple como matrices aunque los Sᵢ no conmuten (error 4·10⁻¹⁶ en
  mallas con obstáculos). Con paredes rígidas, λ²L está entre 0 y 3,93: la cota ≤ 12·I se confirma.
  Órdenes de convergencia: 2,00 y 4,00.
- **Valles de la caja rígida (36).** 80–290 Hz: 7 puntos 13/15 (2 falsos), 25 puntos 15/15 (0).
  160–580 Hz: 7 puntos 20/38 (21 falsos), 25 puntos 37/38 (2). El patrón coincide con el de Codex
  (16/16 y 0; 24/42 con 14 falsos; 40/42 con 1).
- **Área escalonada (34).** A 0° la malla da 84,85 m² (Codex 84,78); a 45°, entre 102,55 y
  104,14 m² según dónde caiga la malla (Codex 103,07). Una cuenta de Sabine con ese aumento de área,
  1,066 s × (84,78/103,07) × (49,91/49,63) = 0,88 s, explica casi todo el descenso del T20 a 45° que
  mide Codex (0,843 s).
- **Mausoleo de Hamilton a 63 Hz (35 y 40).** Con el procedimiento descrito en el informe 35, la IR
  de York da 21,50 y 22,35 s con 13 s de ventana y 20,38 y 20,79 s con 10 s: las cuatro cifras
  coinciden exactamente. Si antes se resta el ruido del final (método de Chu), salen 20,78 y 21,03 s.
  Con cualquiera de los estimadores, los 26,08 y 25,10 s de G2 quedan entre un 12 % y un 28 % por
  encima, canal a canal: la cola de graves sigue siendo demasiado larga.

## Hallazgos nuevos

1. **Colocar al oyente en la malla pesa más que el resto del error.** Con paso por eje, el oyente
   en el centro de su celda deja 0,43° y 0,05 dB. Si se toma la celda más cercana a su posición real
   sin interpolar (hasta media celda de diferencia), sube a 9,7° y 1,5 dB, con 14° de fase entre
   asientos. Para el movimiento continuo (prioridad 2) hace falta interpolar la posición del oyente
   y de la fuente entre celdas, no saltar de una celda a otra.
2. **8030C: el reloj por anillo y el orden 3 ayudan en la reserva.** El desfase por anillo del
   ensayo 34, estimado con la llegada de banda ancha y no con estas frecuencias, baja la fase de
   4,25° a 3,76°, aunque no en todas las frecuencias. Pasar a orden 3, con 12 coeficientes y simetría
   izquierda-derecha, la baja a 3,14°. Con las dos cosas, a 2,71°, y el nivel queda en 0,46 dB.
3. **Dos cortes.** Una mezcla estándar de los dos cortes (cos²ψ·horizontal + sen²ψ·vertical, con
   el ángulo fuera del eje) da 0,57 dB, frente a los 0,86 dB de la rutina de G2. Aun así, la malla de
   10° sigue partiendo el error por algo más de dos.

## Qué no se pudo comprobar

- Las cifras de la sala de conferencias reconstruida desde Fohhn Designer (37–39): los proyectos de
  Designer no están en las carpetas.
- La emisión multipolar del estudio 39 con el AT-661w, el filtro JCA y el tubo, la difracción de
  arista a 3 kHz y la tabla de reflexión en interfaces (40–41). Exigen el motor de G2 o datos que no
  están aquí.
- Los tiempos de GPU y de navegador.
- Las afirmaciones del ensayo 31 (77/118 cancelaciones) y del retardo fraccionario K32.
- El estudio 42 (difracción), que estaba a medio escribir cuando se hizo esta revisión.

## Cómo reproducir

```
python experimentos/v1_operador.py      # sin datos
python experimentos/v2_escalones.py     # sin datos
python experimentos/v3_caja_rigida.py   # sin datos
python experimentos/v4_paso_por_eje.py  # sin datos
python experimentos/v5_8030c_reserva.py # 8030C.npy + desfase del ensayo 34
python experimentos/v6_dos_cortes.py    # 8030C.npy
python experimentos/v7_mausoleo.py      # hamilton-ortf.wav
python experimentos/v8_resumen.py       # tabla
python experimentos/figura.py           # figura (estilo matplotlib por defecto)
```

Los datos de terceros no se incluyen en el repositorio: `datos/LEEME.md` dice cuáles son y dónde
ponerlos.

`herramientas/exportar_geometria.py` convierte las salas BRAS (SketchUp) a OBJ + MTL + JSON, con
materiales, absorción y dispersión por tercios y posiciones de fuentes y micrófonos, para usarlas
en el motor. Usa el lector del ensayo 36. Los archivos que genera son datos de BRAS y tampoco se
suben.

Todo el código de este ensayo es propio. No se ha copiado ni ejecutado código de Codex; sus cifras
se citan de sus informes.
