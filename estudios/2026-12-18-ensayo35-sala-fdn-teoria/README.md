# Ensayo 35 · Validación en una sala medida, RIR2FDN y contraste con la teoría de FDTD

18 de diciembre de 2026 · Sigue al [ensayo 34](../2026-12-18-ensayo34-directividad/). Prueba de tipo D salvo donde se indica.

Contenido:

- **A.** Reflexión del suelo fuera de los meridianos en BRAS CR1.
- **B.** Qué parte de RIR2FDN depende de la IR medida y cuánto error aporta cada parte.
- **C.** Contraste del motor de ondas con el marco teórico de Brian Hamilton (tutorial de DAFx17).

## Resumen

1. **A · BRAS CR1 no sirve para validar la directividad sin su modelo 3D completo.**
   - El altavoz LS1 está en la otra sala, la cámara reverberante. Su «directo» depende de la puerta: entre las dos aperturas de puerta la ventana temprana cambia por completo (−0,5 dB de repetición). Queda descartado.
   - Con LS2, en el laboratorio, la medida se repite casi exactamente entre las dos aperturas: −30,6 dB, 3° y 0,15 dB.
   - Aun así, ningún modelo explica la ventana del suelo: ni omnidireccional, ni niveles, ni la mezcla compleja de meridianos. Todos quedan en torno a 0 dB y con 52–62° de fase. Mover la cota del suelo no lo arregla.
   - El error está en la escena (mesas, equipos y conductos del laboratorio, modelados como cajas en BRAS), no en el altavoz ni en la medida.
2. **B · RIR2FDN solo depende de la sala a través de dos números por banda:** el tiempo de caída T y el nivel inicial L. El resto de la red es fijo.
   - Con T y L medidos, una FDN de 6 líneas reproduce la caída por octavas con 1,2–1,9 dB de error (puerta casi cerrada).
   - Con T y L predichos desde la arquitectura (Eyring con los materiales «initial estimate» de BRAS), el error sube a 7,7–14,4 dB.
   - **El error de la prueba D viene de predecir T y L, no de la FDN.**
   - Con la puerta abierta hay dos pendientes. Una FDN de una sola pendiente por banda se queda en 5–6 dB incluso con los parámetros medidos.
3. **C · El vídeo no se puede ver ni oír desde aquí.** Es el tutorial 2 de DAFx17, *Simulation of Room Acoustics*, de Brian Hamilton (canal AAG Edinburgh). Lo identifiqué por su título y lo contrasté con su obra escrita.
   - El motor ya sigue su línea en las fuentes, la deriva de continua y los contornos pasivos.
   - Hay dos diferencias de rigor: la dispersión del esquema de 7 puntos y los contornos por octava con impedancia real.

## A · Reflexión del suelo en BRAS CR1

**Montaje.**

- Mismo Genelec 8020c en cuatro orientaciones (giros de 90°), dos altavoces y dos micrófonos.
- Origen de tiempos solo por geometría: BRAS compensa la latencia y el directo de las orientaciones frontales cae a 0 muestras de lo previsto.
- Ventanas de Hann (≤ 87 muestras) centradas en el directo y en el suelo previstos.
- Suelo de hormigón: |R| = √(1 − α) con la «initial estimate».
- Directividad del 8020c desde sus meridianos (el subconjunto disponible).
- Se compara el cociente W/D entre 1 y 4 kHz.

| LS2 en el laboratorio (8 casos) | Error complejo W/D | Fase | Nivel de la suma |
|---|---:|---:|---:|
| Repetición de la medida (otra apertura de puerta) | −30,6 dB | 3° | 0,15 dB |
| Omnidireccional | +0,7 dB | 52° | 2,64 dB |
| Niveles como el motor | −0,1 dB | 52° | 2,35 dB |
| Mezcla compleja de meridianos con centro | +0,4 dB | 62° | 2,57 dB |

**Diagnóstico.**

- Se probaron cotas del suelo de −0,24 a +0,08 m (`a_cr1_diagnostico_cota.json`). La mejor es la de los metadatos, y aun así ningún modelo baja de 0 dB.
- Las direcciones de salida de la reflexión sí quedan lejos de los meridianos: P entre 112° y 248° en 12 de 16 casos. Por geometría sería la prueba buscada.
- Pero en la ventana del suelo hay más energía que la del suelo. Para usarla hace falta la geometría completa del laboratorio (el modelo `.skp` de BRAS), y aquí no se puede leer.

**Qué haría falta para cerrar la validación de la prioridad 1:**

- La directividad completa del 8020c (el CSV MPS del zip de BRAS, que supera el límite de copia desde el disco de Darri).
- Una escena con reflexiones fuera de los meridianos y geometría completa. Hay tres opciones:
  - exportar el `.skp` de CR1 o CR4 a OBJ o DAE;
  - usar CR2, que el laboratorio mantiene reservada;
  - buscar una base de datos con altavoz girado ante una sola superficie.

## B · RIR2FDN y la prueba D

[RIR2FDN](https://github.com/gdalsanto/rir2fdn) (Dal Santo et al., DAFx24) combina dos partes:

- **Un núcleo fijo:** seis retardos de 593 a 1.699 muestras a 48 kHz y una matriz de dispersión optimizada para no colorear.
- **Dos filtros que dependen de la sala:**
  - uno de atenuación en dos etapas (Välimäki, Prawda y Schlecht), diseñado a partir de T por tercio de octava;
  - un ecualizador de tono, diseñado a partir del nivel inicial por tercio.

T y L los estima DecayFitNet sobre la IR medida. El propio repositorio avisa de que solo sintetiza la parte tardía, no las primeras reflexiones.

**Consecuencia para Dreamarri.** RIR2FDN es una prueba R tal como viene. Basta sustituir DecayFitNet por la predicción de G2 (T y L por banda desde la arquitectura) para convertirlo en D, sin tocar el núcleo. La FDN pasa a ser una compresión eficiente de la simulación, no un ajuste a una medida.

Ensayo en NumPy (`b_cola_fdn.py`):

- Mismos retardos (escalados a 44,1 kHz) y matriz ortogonal aleatoria, sin el optimizador de color.
- Una red por octava.
- BRAS CR1, LS2, 2 micrófonos × 4 orientaciones × 2 aperturas de puerta.
- Error medio absoluto de la curva de caída por octavas (125 Hz–8 kHz) a 50, 150 y 350 ms después del instante de mezcla:

| | 50 ms | 150 ms | 350 ms |
|---|---:|---:|---:|
| Puerta casi cerrada · R (T y L medidos) | 1,24 dB | 1,90 dB | 1,43 dB |
| Puerta casi cerrada · D (Eyring + BRAS) | 7,70 dB | 9,16 dB | 14,41 dB |
| Puerta abierta (dos pendientes) · R | 2,30 dB | 5,39 dB | 6,15 dB |
| Puerta abierta · D | 8,66 dB | 9,81 dB | 16,97 dB |

**Tiempo de caída por octava (s):**

| | 125 Hz | 250 Hz | 500 Hz | 1 kHz | 2 kHz | 4 kHz | 8 kHz |
|---|---:|---:|---:|---:|---:|---:|---:|
| Medido (puerta casi cerrada) | 0,84 | 0,69 | 0,88 | 0,89 | 0,80 | 0,70 | 0,52 |
| Eyring con «initial estimates» | 2,97 | 1,67 | 1,16 | 0,72 | 0,56 | 0,45 | 0,34 |

Los materiales estimados dejan los graves demasiado vivos y los agudos demasiado secos.

**Límites del ensayo B:**

- El reparto de superficies del laboratorio es una suposición: suelo de hormigón de 34 m² y el resto pintado.
- El nivel D se calcula con Q = 1.
- La FDN es más rala que la medida en 50–300 ms (densidad normalizada 0,63 frente a 0,99), porque no lleva la matriz optimizada de RIR2FDN.

## C · Contraste con el tutorial de Hamilton

**No puedo ver ni escuchar vídeos.** Con su título busqué su obra escrita sobre los mismos temas:

- la tesis doctoral (Edimburgo, 2016);
- Bilbao y Hamilton, *Passive volumetric time domain simulation for room acoustics applications*, JASA 145(4), 2019;
- las notas del proyecto NESS sobre salas virtuales.

Este apartado contrasta ese marco con el motor de ondas de G2 (`waveSolver.js`). **No resume lo que dice el vídeo.**

| Tema | Marco teórico | Motor actual | Valoración |
|---|---|---|---|
| Esquema | Comparar esquemas por isotropía y coste; los de 7 puntos dispersan según la dirección | Salto de rana de 7 puntos, Courant 1/√3, 10 celdas por longitud de onda (6 si falta presupuesto) | Calculado aquí: la velocidad de fase en los ejes cae un 1,1 % a 10 celdas y un 3,1 % a 6. En diagonal no hay error. **Los modos axiales, los más fuertes, son los más desplazados** (hasta medio semitono en lo alto de la banda). El comentario del motor ya da el 3 %, pero no dice que dependa de la dirección |
| Contornos | Impedancia dependiente de la frecuencia en una sola simulación, con filtros pasivos y volúmenes finitos para superficies que no siguen la malla | Escalonado. Una simulación por octava con impedancia **real** a partir de α en incidencia aleatoria (Kuttruff 2.42). Admitancia pasiva solo en revestimientos caracterizados | Choca con el objetivo 2 (impedancia compleja): la parte de ondas descarta la fase del material allí donde no hay revestimiento caracterizado |
| Fuente | Pulso blando de banda limitada; hay que vigilar la deriva de continua | Sinc con ventana de Blackman y cancelación de continua en la fuente | Coherente |
| Fuente o receptor en movimiento | El movimiento sobre la malla puede «oír la rejilla» | Celosías con interpolación bicúbica | Riesgo para las prioridades 2 y 3: medir el error de interpolación a la escala de la celda antes de usarlo en movimiento |
| Pérdidas del aire | Necesarias en simulación de banda ancha | No modeladas en ondas (corte ≤ 400 Hz) | Despreciable en ese rango |

## Contenido

| Archivo | Qué hace |
|---|---|
| `experimentos/a_cr1_suelo.py` | Prueba A. Admite como argumento una cota del suelo para el diagnóstico |
| `experimentos/b_cola_fdn.py` | Prueba B, FDN por octavas en NumPy |
| `resultados/*.json` | Resultados del 18 de diciembre |
| `datos/LEEME.md` | De dónde salen los datos (no se suben) |
