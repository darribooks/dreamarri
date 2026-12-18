# Ensayo 34 · Directividad completa del altavoz en una sala construida

18 de diciembre de 2026 · Prioridad 1 de G2 (ver el [mapa de frentes](../2026-12-18-mapa-frentes-g2/)).

**Pregunta.** ¿Merece la pena llevar al motor 3D la directividad completa del altavoz, con amplitud y fase en cada dirección, en forma de armónicos esféricos? ¿Cuánto mejora la IR de una sala construida desde cero, cuánto cuesta y qué datos hacen falta?

**Regla.** Es una prueba de tipo D: no se usa ninguna IR de la sala. Todas las comparaciones con la medida se hacen en direcciones que el método no ha visto.

![Resumen](resultados/ensayo34.png)

*Izquierda: error al reconstruir la directividad en direcciones no usadas. Derecha: respuesta temprana en el asiento de un estudio construido.*

## Resumen

1. **El mayor salto es añadir fase.**
   - El motor aplica hoy solo un nivel por dirección.
   - Con amplitud y fase, el error de la respuesta temprana en el asiento (200–5.000 Hz) baja de −3 a −5 dB a entre −14 y −20 dB.
   - El error medio de nivel pasa de 3,2–3,9 dB a 0,6–1,4 dB.
   - Los valles falsos bajan de 24–72 a 1–28 por escena.
2. **La esfera completa ayuda sobre todo cuando el sonido sale fuera de los planos horizontal y vertical.**
   - Con solo las polares H y V, el error en el asiento queda entre −13,7 y −16,5 dB.
   - Con la esfera completa (armónicos de orden 10) baja a entre −16,7 y −19,7 dB.
   - La diferencia es mayor en un monitor sin girar en una esquina: −13,7 frente a −19,7 dB. Ahí el 53 % de la energía temprana sale lejos de esos planos.
3. **Orden recomendado: 10** (121 coeficientes por frecuencia), referido al centro acústico.
   - En direcciones no usadas, entre 1,25 y 5 kHz, el error complejo es de −16 dB, el de nivel de 0,8 dB y el de fase de 8°.
   - La tabla actual del motor (niveles por tercio más un retardo por dirección) da −2,3 dB y 48° en esas mismas direcciones.
4. **Antes de usar la fase hay que revisar los datos.** La medición pública del 8030C tiene un desfase de reloj de hasta 50 µs entre anillos de elevación. El anillo horizontal, que contiene el eje, llega unos 50 µs más tarde que los de ±5°.
   - Corregirlo mejora el ajuste entre 3,6 y 7,6 dB por debajo de 5 kHz.
   - Por encima de unos 6 kHz la fase entre direcciones vecinas sigue sin ser coherente en estos datos. Ahí solo es fiable el nivel.
5. **Es viable en el motor.**
   - Una implementación propia en JavaScript reproduce el cálculo de Python con un error de 4·10⁻⁸.
   - Con coeficientes cada 1/12 de octava, evaluar una trayectoria cuesta unos 30 µs y cada altavoz ocupa unos 70 kB. Por ejemplo, 200 reflexiones tempranas cuestan unos 6 ms.
   - El giro del altavoz no requiere rotar los armónicos: basta pasar cada dirección a los ejes del altavoz.
6. **Los datos del catálogo sirven como apoyo, no como verdad.**
   - Las polares H/V del catálogo, del 8030C medido por Audio Science Review, difieren de la medición de Jade en 0,1–0,9 dB hasta ±30°, y en 1,6–2,1 dB a ±90°.
   - Ese es el orden de la variación entre unidades y montajes. Por debajo de esa cifra no tiene sentido exigir más precisión al modelo.

## Datos

| Altavoz | Origen | Qué contiene | Licencia |
|---|---|---|---|
| Genelec 8030C | Stärz, Budnik y Blau, Jade Hochschule, [zenodo 21486919](https://zenodo.org/records/21486919) | Respuestas al impulso en 72 × 37 direcciones (5°), 44,1 kHz. La mitad derecha es copia simétrica de la izquierda | CC BY 4.0 |
| Genelec 8020c | BRAS (Aspöck et al., TU Berlín y RWTH Aachen) | Subconjunto del laboratorio: los cuatro meridianos del sistema «front pole» cada 1° y parches fuera de ellos, entre 1° y 74° del eje | CC BY-SA 4.0 |
| Polares del catálogo | Archivos de `polar-cache` del proyecto, medidos por Audio Science Review (Klippel NFS) | Nivel H y V cada 10° | Sin redistribuir |

No se sube ningún dato al repositorio. Para reproducirlo, ver [datos/LEEME.md](datos/LEEME.md).

## E0 · Control de calidad: reloj por anillo

En el 8030C, el tiempo de llegada del anillo horizontal varía con suavidad (la segunda diferencia tiene 2 µs de desviación típica). En cambio, el meridiano vertical salta decenas de microsegundos entre puntos vecinos.

Se ajustó un modelo con dos partes:

- un retardo físico suave (armónicos de orden 8, con los términos zonales limitados a orden 3);
- un desfase constante por anillo de elevación, que corresponde a cada micrófono del arco.

Los desfases llegan a 50 µs, con una desviación típica de 17,5 µs. Los anillos de ±5° llegan unos 50 µs antes que el anillo del eje. El residuo de llegada después del modelo es de 7 µs.

| Coherencia entre direcciones vecinas (dB, menos es mejor) | 250 Hz | 1 kHz | 2 kHz | 4 kHz | 8 kHz | 16 kHz |
|---|---:|---:|---:|---:|---:|---:|
| Original | −21,4 | −12,2 | −8,8 | −1,6 | +2,0 | +3,9 |
| Con desfase por anillo corregido | −21,8 | −14,3 | −11,0 | −4,8 | +0,1 | +3,7 |
| Solo nivel | −24,9 | −19,4 | −17,8 | −16,8 | −15,5 | −15,1 |

El nivel varía con suavidad en todas las bandas, pero la fase entre vecinos se vuelve incoherente por encima de unos 6 kHz.

**Hipótesis para comprobar en el motor privado.** La tabla `esfera8030.js` guarda un retardo por dirección relativo al eje y podría arrastrar este desfase de reloj. Desde aquí no se ha modificado.

## E1 · Orden y centro acústico (8030C, datos corregidos)

Montaje del ajuste:

- Se entrena con la rejilla de 10° (614 direcciones en toda la esfera) y se evalúa en 972 direcciones intermedias del lado medido.
- Las métricas se ponderan por área.
- El nivel y la fase se miden donde la señal supera −20 dB respecto del eje.

| Método | 250–1.000 Hz | 1.250–5.000 Hz | 6.300–16.000 Hz |
|---|---|---|---|
| Tabla tipo motor (tercio + retardo, bilineal) | −8,3 dB · 0,62 dB · 22° | −2,3 dB · 0,96 dB · 48° | −0,4 dB · 0,90 dB · 65° |
| Vecino más cercano complejo | −20,2 · 0,44 · 4,4° | −9,8 · 1,09 · 19° | −0,8 · 1,33 · 56° |
| Armónicos orden 6 con centro | −24,9 · 0,31 · 2,2° | −12,4 · 1,53 · 12° | −2,1 · 4,00 · 56° |
| **Armónicos orden 10 con centro** | **−26,2 · 0,25 · 1,9°** | **−16,4 · 0,82 · 8,0°** | −3,5 · 3,09 · 50° |
| Armónicos orden 14 con centro | −26,8 · 0,25 · 1,5° | −18,4 · 0,58 · 6,1° | −5,3 · 2,20 · 45° |
| Armónicos orden 10, solo nivel | nivel 0,25 dB | nivel 0,92 dB | **nivel 1,03 dB** |

Cada celda da tres valores: error complejo normalizado, error medio de nivel y error medio de fase.

- **Sin corregir el reloj**, el orden 10 con centro se queda en −22,6 y −8,8 dB en las dos primeras zonas.
- **Por encima de 6 kHz** el ajuste complejo pierde nivel (3 dB). Ahí conviene usar los armónicos solo para el nivel.
- **El centro acústico** que más alisa la fase sale entre 55 y 85 mm por delante del origen de Jade y cerca de su altura, pero cambia de un tercio a otro. Para E3 y E4 se usa un centro fijo, (65, 0, 45) mm. Falta referirlo a la caja del altavoz: el origen físico de Jade no está documentado en estos datos.

## E2 · Esfera reconstruida desde las polares H y V

Esto es lo que publica un fabricante y lo que guarda el catálogo.

Se comparan tres reconstrucciones:

- **(a) Mezcla de niveles como `speakerRadiation.js`:** peso cos²P entre los semimeridianos, sin fase.
- **(b) La misma mezcla en complejo:** nivel en dB y fase del promedio complejo, después de referir los meridianos al centro acústico estimado solo con ellos.
- **(c) Armónicos ajustados únicamente con los meridianos.**

| 8030C · 918 direcciones fuera de los meridianos | 250–1.000 Hz | 1.250–5.000 Hz | 6.300–16.000 Hz |
|---|---|---|---|
| (a) Niveles, como el motor | −2,0 · 0,53 · 58° | +1,2 · 1,54 · 84° | +2,7 · 1,32 · 88° |
| (b) Mezcla compleja con centro | −18,1 · 0,54 · 5,0° | −7,5 · 1,57 · 22° | −0,1 · 1,53 · 62° |
| (c) Armónicos con solo meridianos | −13,4 · 1,48 · 6,5° | −5,7 · 4,61 · 38° | −0,8 · 10,4 · 69° |
| Referencia: esfera de 10°, orden 10 | −26,4 · 0,24 · 1,9° | −16,3 · 0,82 · 8,0° | −3,6 · 3,10 · 50° |

| 8020c BRAS · 2.964 direcciones de 1° a 74° del eje | 250–1.000 Hz | 1.250–5.000 Hz | 6.300–16.000 Hz |
|---|---|---|---|
| (a) Niveles, como el motor | −13,5 · 0,07 · 13° | −0,4 · 1,01 · 68° | +2,8 · 1,44 · 106° |
| (b) Mezcla compleja con centro | −22,5 · 0,07 · 3,4° | −9,0 · 1,01 · 18° | −1,0 · 1,44 · 49° |
| (c) Armónicos con solo meridianos | −14,8 · 1,54 · 3,5° | −8,0 · 3,93 · 27° | −1,2 · 9,65 · 71° |

Con solo dos polares, la mejor opción es la mezcla compleja referida al centro. Ajustar armónicos con datos tan escasos es peor. Frente a la esfera completa, se pierden unos 9 dB de error complejo y se duplica el error de nivel entre 1,25 y 5 kHz.

**Comparación con el catálogo (E2b).** Las polares de ASR en `polar-cache` y la medición de Jade del mismo modelo difieren de media 0,73 dB en horizontal y 1,19 dB en vertical. La diferencia crece con el ángulo y en el vertical a 16 kHz (2,5 dB).

## E3 · Sala construida desde cero

La escena es un estudio rectangular de 6 × 4,5 × 2,8 m con un par de 8030C. Se calcula el directo y las reflexiones de primer y segundo orden, con |R| = 0,8 sin fase propia para aislar el efecto del altavoz.

Cada trayectoria sale en una dirección. La «verdad» es la medida del 8030C en la dirección medida más próxima, y todos los métodos se evalúan en esa misma dirección.

En la versión estricta, las direcciones solo pueden caer en puntos que ningún método ha usado: fuera de la rejilla de 10° y fuera de los meridianos.

Se probaron tres escenas:

- **Estéreo a oído:** altavoces a 1,2 m de altura, dirigidos al oyente, con 18 posiciones de escucha alrededor del punto óptimo.
- **Altavoces altos inclinados:** a 1,7 m, dirigidos a un oído a 1,1 m.
- **Monitor en esquina sin girar.**

Resultados de la versión estricta, entre 200 y 5.000 Hz:

| Escena (energía temprana fuera de los planos H y V) | Omnidireccional | Motor actual (niveles) | Solo H y V, complejo | Esfera, orden 10 |
|---|---|---|---|---|
| Estéreo a oído (21 %) | +0,6 dB · 5,1 dB · 131 falsos | −5,3 · 3,23 · 72 | −14,2 · 0,98 · 28 | **−16,7 · 0,64 · 11** |
| Altavoces altos inclinados (33 %) | +2,9 · 6,1 · 78 | −3,3 · 3,79 · 48 | −16,5 · 0,87 · 6 | **−17,3 · 0,80 · 3** |
| Monitor en esquina sin girar (53 %) | +2,2 · 6,1 · 42 | −3,1 · 3,92 · 24 | −13,7 · 1,44 · 6 | **−19,7 · 0,68 · 1** |

Cada celda da tres valores: error complejo del asiento, error medio de nivel y valles falsos de al menos 6 dB. La versión sin restricción da cifras muy parecidas (`e3_sala_construida.json`).

Entre 5 y 16 kHz ningún método baja de −10 dB, porque la fase de la medida tampoco es coherente (E0). Un modelo híbrido (fase compleja hasta 5 kHz y solo nivel por encima) no mejoró el resultado y se descarta.

**Una observación sobre la validación.** Las escenas de referencia de BRAS que ya usa el laboratorio (RS1, RS2 y RS4) tienen altavoz y micrófonos en un mismo plano y dirigidos dentro de él. Sus reflexiones salen por un meridiano. Por eso **no pueden distinguir la esfera completa de las polares H y V**. Para validar la prioridad 1 con medidas hace falta una escena con reflexiones fuera de esos planos, por ejemplo los recintos CR de BRAS o una medición propia.

## E4 · Viabilidad en el motor 3D

[`motor/directividadSH.mjs`](motor/directividadSH.mjs) incluye:

- armónicos reales por recurrencia;
- coeficientes complejos referidos al centro acústico;
- vuelta al origen de colocación con e^{+jk·r̂·c};
- paso de cada dirección del mundo a los ejes del altavoz.

Coincide con Python con un error relativo máximo de 4·10⁻⁸. Tiempos en Node 22, con dos núcleos (varían un ±40 % entre ejecuciones):

| Formato | Frecuencias | µs por trayectoria | Memoria por altavoz | 200 trayectorias |
|---|---:|---:|---:|---:|
| Tercios, orden 10 | 19 | 7–10 | 18 kB | 1,4–1,9 ms |
| 1/12 de octava, orden 10 | 75 | 32 | 72 kB | 6,4 ms |
| 1/12 de octava, orden 14 | 75 | 57 | 132 kB | 11,5 ms |
| Cada línea de FFT, orden 10 | 734 | 220–300 | 700 kB | 44–60 ms |

¿Cuántas frecuencias hay que guardar? Se probó en direcciones no usadas, entre 200 y 5.000 Hz, interpolando nivel y fase (ya referida al centro):

- **1/12 de octava:** −16,6 dB, frente a −17,6 dB guardando todas las líneas.
- **1/6 de octava:** −15,1 dB.
- **Tercios:** −12,9 dB.

**Dónde encaja en el motor.**

- Hoy `speakerDirectivityGainAtFreq` (App.js) devuelve una **ganancia real** por dirección y frecuencia, a partir de `sourcePressure` y `measuredRadiation`.
- La directividad compleja necesita que cada trayectoria temprana lleve una **respuesta compleja** en lugar de un escalar por banda. Después se sintetiza un filtro corto por trayectoria antes de sumarla en su retardo.
- Ese es el cambio de estructura. El cálculo en sí cabe holgadamente en el presupuesto de un arrastre.
- El trazado de rayos de la cola sigue en energía: le basta el nivel por armónicos en tercios.

## Qué propondría (sin integrarlo todavía)

1. Mantener la colocación en la referencia mecánica del altavoz. Guardar los coeficientes respecto de su centro acústico, junto con la posición de ese centro en la caja.
2. Para las reflexiones tempranas, usar la esfera completa compleja de orden 10 cada 1/12 de octava hasta unos 5 kHz. Por encima, solo nivel.
3. Para los altavoces del catálogo que solo tienen polares H y V, usar la mezcla compleja referida al centro y marcarlo como aproximación.
4. Limpiar cada conjunto de datos antes de usarlo: desfases de reloj, simetrías copiadas y origen físico.

## Límites

- Hay un solo altavoz con esfera completa (8030C) y un segundo (8020c) solo cerca del eje.
- Las paredes de E3 son ideales: no se ha medido ninguna sala con estos altavoces.
- La verdad de alta frecuencia está limitada por la propia medición.
- Los tiempos son de Node, no de un navegador en un equipo real.
- No se ha modificado el motor privado ni la web pública.

## Cómo reproducirlo

```
pip install -r requirements.txt
python herramientas/preparar_8030c.py Genelec_8030C_SourceDirectivity.sofa
python experimentos/e0_reloj_por_anillo.py
python experimentos/e1_orden_y_centro.py original
python experimentos/e1_orden_y_centro.py corregida
python experimentos/e2_desde_meridianos.py
python experimentos/e2b_catalogo_vs_medida.py
python experimentos/e3_sala_construida.py
python experimentos/e3_sala_construida.py estricto
python experimentos/e4_exportar.py
node experimentos/e4_motor.mjs
python experimentos/e4b_resolucion_frecuencia.py
python experimentos/figura.py
```

Cada script tarda menos de 10 s.

- E2 necesita el subconjunto del 8020c.
- E2b necesita las polares del catálogo.
- La herramienta de preparación se comprobó: reproduce bit a bit la rejilla que usa el laboratorio.
