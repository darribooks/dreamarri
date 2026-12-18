# Ensayo 36 · Geometría real de BRAS y directividad en salas medidas

18 de diciembre de 2026 · Sigue al [ensayo 35](../2026-12-18-ensayo35-sala-fdn-teoria/), cuyo paso pendiente era validar la directividad fuera de los meridianos en una sala medida.

![Resumen](resultados/ensayo36.png)

**a.** CR4, auditorio. Error de nivel entre las cuatro orientaciones del altavoz, ventana a ventana, entre 2 y 4 kHz. Cada punto es una ventana alrededor de un camino. La raya negra es la mediana. «Niveles» es la mezcla de meridianos que usa hoy el motor, sin fase. «Compleja» es la mezcla con fase y centro acústico del ensayo 34.

**b.** CR1, laboratorio. Residuo complejo, que incluye la fase, en las ventanas con un camino dominante. «Repetida» compara la misma medida hecha con la puerta en otro ángulo. Es el suelo de lo que la medida permite ver.

## Resumen

1. **Ya se puede leer la geometría 3D real de BRAS.** Los modelos `.skp` (SketchUp 2015) se leen con un lector propio, `herramientas/skp_mfc.py`. Las superficies por material coinciden con las que publica BRAS:
   - **CR1:** absorbente 12,70 m² (BRAS 12,70) y hormigón 150,41 m² (BRAS 150,41).
   - **CR4:** los ocho materiales coinciden al 0,1 m²; total 5851,5 m² frente a 5851,3.

   Con esto se puede sustituir la planta simplificada de CR4 que usa hoy el motor. Las salas CR2 y CR3 no se han tocado: son la prueba ciega de Codex.
2. **La prueba limpia de directividad en sala es girar el altavoz.** En CR1 y CR4 el mismo Genelec 8020c se midió en cuatro orientaciones sin moverlo de sitio. Entre una orientación y otra, la sala, los materiales y la cadena de medida no cambian; solo cambia la dirección por la que cada camino sale del altavoz.
3. **En nivel, la directividad explica lo que cambia al girar, y fuera de los meridianos no se pierde precisión.**
   - CR4 entre 2 y 4 kHz: el error baja de 4,8 a 3,1 dB en 14 ventanas sobre los meridianos y de 4,2 a 3,4–3,5 dB en 16 ventanas fuera de ellos (salen a 11–40° de los meridianos). La dispersión entre ventanas es de 1,2 a 2,3 dB, así que las dos cifras no se distinguen.
   - CR1, sonido directo: de 6,0 a 0,7 dB, con una repetición de la medida de 0,04 dB.
   - CR1, reflexión del suelo, que sale hasta a 38° de los meridianos: de 4,3 a 0,5–0,6 dB.
   - La mezcla compleja y la de niveles dan el mismo error de nivel. Es lo esperado: comparten la misma magnitud.
4. **La fase no se puede validar con estos datos.** Con fase incluida, el residuo se queda entre −2 y −8 dB en todos los modelos, cuando la medida se repite a −24 / −35 dB.
   - El motivo está en el sonido directo. Entre orientaciones llega con retrasos que no cuadran con la directividad anecoica: hasta 5, 8 y 6 muestras (4 a 6 cm) frente a la orientación que mira al micrófono.
   - Una vez quitado ese retraso puro, la fase restante solo se desvía 3–21°.
   - Lo más probable es la colocación: el punto de giro del altavoz en la sala no coincide con el origen de la medida anecoica, o el altavoz se movió unos centímetros al girarlo.
   - En cámara anecoica, la mezcla compleja sí es mucho mejor fuera de los meridianos: −15,6 frente a −2,5 dB entre 1 y 2 kHz, en 1346 direcciones medidas.
5. **Consecuencia para G2.** La reconstrucción de la esfera desde las polares H/V (prioridad 1) no es lo que limita la precisión en una sala real: fuera de los meridianos no aparece error añadido. La fase de la directividad solo aportará en sala si la posición del altavoz se conoce al centímetro. Lo que hoy marca el error en sala es la colocación y la geometría.

## A · Lector de SketchUp

[`herramientas/skp_mfc.py`](herramientas/skp_mfc.py) es código propio. Lee archivos SketchUp clásicos (2013–2020, contenedor MFC `CArchive`). La disposición de los campos sale de la descripción pública del proyecto OpenSKP (MIT), sin usar su código, y se comprobó byte a byte con los modelos de BRAS.

**Qué lee:**
- materiales (también con textura BMP o JPEG), capas y definiciones de componentes;
- caras con huecos, aristas, arcos y curvas;
- atributos (incluidos los diccionarios RAVEN de BRAS);
- grupos e instancias con su transformación;
- miniaturas y rótulos (estos últimos solo para saltarlos).

`caras(modelo)` devuelve los polígonos en metros con su normal y sus materiales de delante y de detrás.

| Modelo | Caras | Comprobación |
|---|---:|---|
| CR1, salas con la puerta en el ángulo 1 | 92 | Absorbente 12,70 m² (BRAS 12,70). Hormigón 133,11 + 17,30 m² de una pared sin material asignado = 150,41 (BRAS 150,41). Mesas y equipos 35,95 m² (BRAS 36,15, con la puerta en el ángulo 3) |
| CR4, modelo con fuentes y receptores | 4173, de ellas 1841 de sala | Linóleo 638,0, butacas 557,4, ladrillo 698,5, paneles de madera 326,2, parquet 193,5, hormigón 1773,9, paneles blancos 1655,4 y ventanas 8,5 m²: todos iguales a BRAS |

**Límites del lector:**
- No lee archivos de SketchUp 2021 o posteriores (otro formato).
- El modelo de medida de CR1 se detiene en una clase desconocida de la raíz; se usó el modelo de salas, que tiene la misma geometría.
- Los rótulos se saltan sin interpretarlos.

## B · Prueba de orientaciones

Para cada fuente y micrófono se calculan los caminos especulares de orden 0, 1 y 2 sobre la geometría real (`experimentos/sala.py`), comprobando que ningún tramo atraviese otra cara. En CR4, solo superficies de al menos 1 m².

**Ventanas.** Alrededor de cada camino de orden ≤ 1 se abre una ventana Tukey de −0,6 a +1,6 ms. Dentro se sintetizan todos los caminos que caen en ella, con:
- la respuesta en eje del 8020c;
- la directividad de cada modelo en su dirección de salida;
- la reflexión de los materiales: √(1 − α) con las estimaciones iniciales de BRAS en CR1. En CR4 solo están aquí las estimaciones ajustadas.

**Comparación.** Una sola ganancia compleja por frecuencia, común a las cuatro orientaciones, absorbe lo que no cambia al girar. Se miden dos cosas:
- el error de los niveles por banda entre orientaciones, sin fase e inmune a la colocación;
- el residuo complejo, que incluye la fase.

**Selección de ventanas.**
- Al menos el 90 % de la energía prevista entre 1 y 8 kHz es del camino objetivo.
- En CR1 la ventana tiene que repetirse (≤ 0,5 dB) con la puerta en el otro ángulo.
- «Fuera de meridianos»: el camino sale a ≥ 10° de los planos H y V del altavoz en alguna orientación.

**Error de nivel entre orientaciones (dB RMS) por banda (1–2 / 2–4 / 4–8 kHz):**

| Ventanas | Omni | Niveles (motor) | Compleja | Medida repetida |
|---|---|---|---|---|
| CR1, directo (2) | 4,2 / 6,0 / 8,0 | 0,5 / 0,7 / 1,8 | 0,5 / 0,7 / 1,8 | 0,04 / 0,04 / 0,06 |
| CR1, suelo, hasta 38° fuera de los meridianos (1, aislamiento 0,89) | 3,3 / 4,3 / 6,0 | 0,3 / 0,6 / 1,2 | 0,5 / 0,5 / 1,4 | 0,02 / 0,04 / 0,05 |
| CR4, en meridianos (14) | 2,8 / 4,8 / 5,2 | 2,7 / 3,1 / 3,8 | 2,8 / 3,1 / 3,7 | — |
| CR4, fuera de meridianos (16) | 2,7 / 4,2 / 4,9 | 2,4 / 3,4 / 2,9 | 2,4 / 3,5 / 3,1 | — |

**Residuo complejo (dB):**

| Ventanas | Omni | Niveles (motor) | Compleja | Medida repetida |
|---|---|---|---|---|
| CR1, directo | −3,0 / −2,3 / −1,2 | −6,7 / −7,2 / −5,4 | −8,5 / −6,3 / −6,2 | −34,7 / −30,1 / −24,4 |
| CR4, fuera de meridianos | −1,3 / −1,5 / −1,5 | −2,0 / −2,5 / −3,1 | −2,0 / −2,3 / −3,1 | — |

**Por qué la fase no cuadra** (`c_parches_y_tiempos.json`). Se compara el directo de CR1 entre orientaciones con lo que predice la directividad anecoica:
- en el micrófono 4, frente a la orientación que lo mira, las demás llegan 5,0, 8,1 y 6,1 muestras más tarde de lo previsto;
- en el micrófono 3, −1,2, +3,6 y −0,4 muestras;
- descontado ese retraso, la fase restante es casi plana (3–21°).

Un desplazamiento rígido del punto de giro no lo explica: el mejor ajuste deja errores de hasta 5 muestras. La colocación del altavoz en cada orientación no se conoce con la precisión que exigiría validar la fase (unos 2 cm a 8 kHz).

**En cámara anecoica**, sobre los parches medidos del 8020c fuera de los meridianos (1346 direcciones a ≥ 10° de los dos planos):

| | 1–2 kHz | 2–4 kHz | 4–8 kHz |
|---|---:|---:|---:|
| Mezcla compleja: NMSE | −15,6 dB | −6,2 dB | −1,5 dB |
| Niveles (motor): NMSE | −2,5 dB | +0,9 dB | −0,2 dB |
| Ambos: error de nivel medio | 0,28 dB | 2,39 dB | 1,20 dB |

## Contenido

| Archivo | Qué hace |
|---|---|
| `herramientas/skp_mfc.py` | Lector de `.skp` clásico y extracción de caras con materiales |
| `experimentos/sala.py` | Geometría de una sala BRAS y caminos especulares con oclusión |
| `experimentos/a_orientaciones.py` | Prueba de orientaciones (`python a_orientaciones.py CR1` o `CR4`) |
| `experimentos/b_resumen.py` | Agrupa las ventanas (`python b_resumen.py 0.9`) |
| `experimentos/c_parches_y_tiempos.py` | Parches anecoicos y retrasos del directo en CR1 |
| `experimentos/figura.py` | Figura resumen |
| `comun.py` | Utilidades de directividad (las mismas del ensayo 35) |
| `resultados/*.json` | Resultados del 18 de diciembre |
| `datos/LEEME.md` | De dónde salen los datos (no se suben) |
