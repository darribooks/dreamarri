# Mapa de frentes abiertos de G2

18 de diciembre de 2026 · Lectura de contexto, sin experimentos nuevos.

Este documento reúne lo que hay que tener presente antes de seguir con el motor G2 de Dreamarri:

- qué intenta conseguir;
- con qué nivel de cálculo trabaja hoy el laboratorio privado;
- qué aportan los artículos de la carpeta «Dreamarri datos», en especial las FDN entrenables;
- qué queda abierto en cada prioridad.

No resuelve ningún frente: solo los ordena.

Fuentes leídas:

- Los 18 PDF de «Dreamarri datos» y la documentación de BRAS.
- Los estudios 01 a 33 del laboratorio («estudio-2026-12-17»).
- Los resultados resumidos de «resultados/».
- El [ensayo 33](../2026-12-18-ensayo33-spaudiopy/).

No se ha modificado ninguna carpeta de origen.

## 1. Qué pretende el motor

Dreamarri construye una escena acústica ficticia y la modela en 3D. La escena incluye geometría, materiales, altavoz, montaje y posición de escucha. Con ella se obtiene **una IR decente** de ese espacio. El objetivo secundario es desplazarse después por el entorno 3D; ese punto sigue abierto a revisión.

El criterio que manda es el **menor margen de error**.

El laboratorio ya formula cuatro preguntas que separan lo que se puede afirmar (02-Diagnóstico):

| Prueba | Qué se permite usar | Papel |
|---|---|---|
| **D** · ¿Cómo sonaría un diseño nuevo? | Geometría, posición, fuente, montaje y datos de materiales independientes. Ninguna IR de esa sala | **Es el objetivo de Dreamarri** |
| C · ¿Puedo calibrar una sala conocida? | Un número declarado de medidas de ese recinto | Diagnóstico |
| I · ¿Cómo cambia la escucha entre dos puntos? | IR de apoyo y posiciones de los extremos | Diagnóstico y movimiento |
| R · ¿Puedo recrear una IR dada? | La IR objetivo o sus métricas | Control de ajuste y coste |

Regla práctica: una mejora que solo aparece en C, I o R no demuestra que D mejore. El tercer objetivo principal («síntesis desde cero») es exactamente la prueba D.

## 2. Nivel de cálculo actual del laboratorio

Resumen del estado al 17–18 de diciembre (revisión base pública `e6759389`). Las cifras proceden de los informes del laboratorio y tienen protocolos distintos, así que no se combinan en una puntuación.

| Bloque | Qué calcula hoy | Límite conocido |
|---|---|---|
| Geometría temprana | Trazado de rayos (128.000 por caso en EDR), fuentes imagen sobre caras finitas, alturas, objetos y dispersión | Error de geometría y error de material se compensan entre sí |
| Aristas y obstáculos | Difracción de segundo orden y transmisión por ley de masa (ensayos 10–12, BRAS RS5) | El primer pulso de RS5 no se reproduce en forma ni en energía |
| Graves | Malla de ondas FDTD con reciprocidad y contornos de impedancia: ramas RLC pasivas ajustadas a JCA/JCAL, siguiendo a Bilbao | En Genesis 6 falta el valle de 14,59 dB a 326 Hz |
| Materiales | Modelos JCA/JCAL contra cinco probetas de tubo (Gaborit et al., Zenodo 3967083) | Validado solo a incidencia normal, sin montaje real ni ángulo oblicuo |
| Emisor | Directividad de nivel, tiempo de emisión por dirección y armónicos esféricos de SAF (ensayo 32). Centro acústico estimado (ensayos 31 y 33) | Sin vías separadas, sin cruce y sin fase fuera de eje fiable |
| Suma temprana | Presión compleja por llegada, con fase relativa al directo | Error medio de fase de 34–55° según el ensayo; muchos mínimos sin localizar |
| Cola | Síntesis por octavas con densidad, semillas y pérdidas. Piloto de FDN en NumPy (ensayo 19) | York: graves +7,6 dB y 8 kHz −4,4 dB a 250 ms. Hamilton y Audimax: menos densidad |
| Reproducción | AudioWorklet con DSP en WebAssembly, convolución particionada y campo en celosías para mover fuentes sin resolver de nuevo | El fundido entre IR crea cancelaciones falsas (−56 dB en el ensayo 32) |
| Métricas | EDC, EDR en 64 bandas mel, densidad por ventanas, pérdida espectral multiescala (DDSP), error de fase compleja, emparejamiento de mínimos | Falta una prueba ciega de escucha |

Datos de validación en disco o descargados: dEchorate, MOTUS (1.857 RIR), BRAS (RS1–7 y CR1–4), York, Hamilton, Genesis 6, Schiavoni (64 micrófonos), tubo de Gaborit y HOMULA‑RIR.

## 3. Qué aportan los artículos de «Dreamarri datos»

### 3.1 FDN entrenables: el núcleo de la carpeta

| Trabajo | Qué entrena | Contra qué | Lección para G2 |
|---|---|---|---|
| Dal Santo, Prawda, Schlecht y Välimäki, *Differentiable FDN for Colorless Reverberation*, DAFx23 | Matriz ortogonal (exponencial de antisimétrica) y ganancias b, c | Respuesta plana: pérdida espectral más penalización L2/L1 de escasez | Quita la coloración **propia de la red** sin tocar la de la sala |
| Dal Santo et al., *Optimizing tiny colorless FDNs*, EURASIP JASMP 2025:13 | Igual con 4 líneas, más barato | Planitud y densidad; prueba con 14 oyentes | Pocas líneas pueden bastar; la dispersión modal explica solo parte de lo percibido |
| Mezza, Giampiccolo, De Sena y Bernardini, *Learnable delay lines*, EURASIP JASMP 2024:51 | **Todo**, incluidos retardos fraccionarios (retardo Pei–Lai en frecuencia) | EDC lineal y densidad de ecos diferenciable de **una IR medida** | Ajusta temprana y tardía a la vez. Coste ≈ 4 MFLOPS con N = 6 a 44,1 kHz, frente a unos 200 MFLOPS de convolución por bloques |
| Mezza, Giampiccolo y Bernardini, *Frequency-dependent decay*, DAFx24 | Filtros FIR de atenuación y salida aprendidos | Pérdida EDR en escala mel | Sin EDR por bandas la FDN acierta la caída global y falla por frecuencia. Aparece una respuesta en peine en varias bandas |
| Giampiccolo et al., *HOM arrays with differentiable FDNs*, DAFx25 | FDN de una entrada y varias salidas para arrays de orden superior (HOMULA‑RIR) | EDR multirresolución, envolvente de energía y diferencia de nivel entre canales en primer orden ambisónico | Puente hacia micrófonos virtuales y campo espacial (prioridad 5) |
| Lyster y Erkut, *Differentiable NN for reverb parameter estimation*, SMC 2022 (46.pdf) | Parámetros de un plugin FDN en JUCE | Señal reverberada | Con gradientes por diferencias finitas es muy lento. Solo funciona cuando la arquitectura objetivo es la misma |

**Conclusión clave: todos estos trabajos son pruebas R.** Ajustan la red a una IR que ya existe. El laboratorio lo había advertido (anexo 06‑FDN): un filtro aprendido de una IR contiene todo lo que captó el micrófono. No identifica la impedancia de una pared, la directividad ni el equipo, ni resuelve un cambio de posición.

Para que una FDN sirva a la prueba D, sus parámetros deben salir de la arquitectura y los materiales, no de la IR destino.

**Estado del piloto del laboratorio (ensayo 19):**

- Red de 4 u 8 líneas, ortogonal por Cayley, entrenada con Adam en 180 pasos y 3 semillas.
- Optimizar solo la planitud da la menor dispersión, 3,03 dB, pero deja la red de 4 líneas sin densidad.
- Cada pérdida aislada engaña; hay que vigilar planitud, densidad, T20 y EDR a la vez.
- No se ha entrenado ninguna cola de una sala real.

**Frentes abiertos de las FDN:**

1. **Relevo temprano–tardío.** Entrenar solo la parte posterior al campo temprano ya modelado, sin duplicar el directo ni inventar reflexiones. Ningún artículo de la carpeta lo hace: Mezza 2024 ajusta toda la IR.
2. **Coloración propia frente a coloración de sala.** Primero neutralizar la red (Dal Santo) y después imponer la envolvente por bandas (Mezza 2024). Así la coloración real de la sala sobrevive y la artificial desaparece.
3. **De la arquitectura a los parámetros (prueba D).** Hay dos caminos que habría que comparar:
   - Una red de dispersión diferenciable (SDN) con absorción por pared, donde cada nodo representa una superficie. Está citada por el laboratorio: Mezza et al., DAFx25, con código `ilic-mezza/differentiable-sdn`.
   - Una correspondencia aprendida «sala → parámetros», entrenada con muchas escenas simuladas por el propio G2 y nunca con la IR de prueba.
4. **Peine espectral en las FDN filtradas.** Es el inconveniente que el propio DAFx24 señala. Debe medirse antes de cualquier escucha.
5. **Movimiento.** Una FDN invariante no sabe dónde está el oyente. La cola compartida es razonable, pero el relevo y la energía temprana sí dependen de la posición.

### 3.2 El resto de la carpeta

| Documento | Utilidad para G2 |
|---|---|
| BRAS, documentación (Aspöck et al.) | Base de validación principal. Directividad compleja del Genelec 8020c y del dodecaedro (SH orden 20, magnitud y fase desenrollada). Factores de reflexión in situ por división espectral de IR enventanadas. Tubo ISO 10534‑2. Absorción «inicial» y «ajustada», esta última calibrada al RT (prohibida en D) |
| Luo et al., *Neural Acoustic Fields*, NeurIPS 2022 (arXiv 2204.00628) | IR continua para cualquier par emisor–oyente. Referencia para movimiento y mapas, pero aprende de una escena medida (I/R) |
| Pardo‑Quiles, tesis por compendio, y *PARDOS*, IEEE Access 2020 | Difracción múltiple sobre obstáculos con distintos modelados. Base de los ensayos de aristas |
| Mansilla, FIA 2014 | Tres programas comerciales dan valores distintos de los mismos parámetros ISO 3382. Discrepancias máximas en 125–250 Hz y en T30. Hay que fijar un único analizador |
| González Pacheco, TFM UPM 2016 (ISO 3741/3745) | Potencia acústica de fuentes de referencia. Útil para el nivel absoluto del emisor |
| Moreno Termens, *AuralSpace*, TFG 2026 | Auralización web con Three.js y Web Audio. Mismo dominio de producto, menor ambición física |
| Aranzadi, PFC 2012 (auralizaciones orquestales con ODEON) | Método de test psicoacústicos para validar auralizaciones |
| Abad Sorbet, TFM (sala Ritmo y Compás con EASE) | Ejemplo completo de estudio acústico y electroacústico de una sala real con trazado de rayos |
| Lebrón Ruiz, PFC 2016 (dummy head) | Construcción de una cabeza binaural. Escucha posterior, fuera de la validación de uno o dos micrófonos |
| Fraga Domingo, TFG UPV (MLP) | Estimar parámetros de sala con una red sencilla a partir de audio |
| Qu et al., *Scientific Reports* (CNN 3D multicanal) | Clasificación de escenas. Lectura en el ensayo 21. **Está duplicado** con «Sobre la representacion…pdf» |
| Wu et al., *3D ShapeNets*, CVPR 2015 (más el README de ModelNet10) | Representar geometría como vóxeles. Posible entrada para una correspondencia «sala → parámetros» |

**Lo que no está en la carpeta y hará falta:**

- Medida del centro acústico y de la directividad por vías.
- Métodos in situ de impedancia compleja: sonda p‑u, Mommertz y doble micrófono.
- Retardo fraccionario variable y Doppler.
- Convolución variable en el tiempo para la cola.
- La SDN diferenciable de 2025.
- RIR2FDN (Dal Santo et al., DAFx24).
- Modelos de cola para salas acopladas (Kirsch et al., JAES 2023), necesarios para BRAS CR1.

## 4. Prioridades de investigación de G2

Orden propuesto por Darri. Para cada una: punto de partida y frente abierto.

| # | Prioridad | Punto de partida | Frente abierto |
|---|---|---|---|
| 1 | **Directividad completa del altavoz con armónicos esféricos (SAF)** | [Ensayo 34](../2026-12-18-ensayo34-directividad/): orden 10 con centro y fase, viable en JS (unos 30 µs por trayectoria). [Ensayo 35](../2026-12-18-ensayo35-sala-fdn-teoria/): CR1 no valida fuera de meridianos sin su geometría completa. [Ensayo 36](../2026-12-18-ensayo36-geometria-orientaciones/): con la geometría real y el giro del altavoz, fuera de meridianos no hay error añadido en nivel; la fase no es verificable en BRAS por la colocación (4–6 cm). Ensayo 32: emisión por punto de integración. Mejora el nivel en 7 de 10 parejas. Ensayo 33: spaudiopy equivale a SAF y el centro acústico en agudos baja el error frontal a 16 kHz de 13,0 a 3,9 dB | Separar woofer y tweeter: hay cancelaciones de −15 dB a 30° hacia abajo en el cruce (3,15 kHz). Fase trasera inservible en la medida. Hay que fijar la convención de ejes, la normalización y la fase. Ninguna polar fiable sale de una ficha comercial |
| 2 | **Movimiento continuo del directo con retardo fraccionario variable** | Ensayo 33: sinc de 8 coeficientes. Sin cancelaciones, dentro de 0,5 dB hasta 16 kHz. [Ensayo 37](../2026-12-19-ensayo37-revision-g2/): en la malla de ondas, tomar la celda más cercana al oyente sin interpolar añade 9,7° de fase y 1,5 dB (0,43° y 0,05 dB con el oyente en su celda) | Interpolar también la directividad y la ganancia. Interpolar la posición del oyente y de la fuente dentro de la malla. Medir microcortes y latencia reales en el AudioWorklet |
| 3 | **Movimiento independiente de cada reflexión temprana** | Fuentes imagen con identidad por camino. Campo en celosías para graves | Seguir cada camino sin perder su identidad cuando cambia la visibilidad: aparición y desaparición sin clics. Conservar la fase de material y del emisor por camino |
| 4 | **Convolución dinámica de la cola** | Convolución particionada y tvconv de SAF como referencia | Separar llegadas con retardo variable y parte difusa antes de fundir. Decidir entre FDN compartida y convolución dinámica |
| 5 | **Micrófonos virtuales y mapas 3D de energía** | saf_hoa, beamformer y powermap. HOMULA‑RIR. Giampiccolo DAFx25 | Hace falta un campo codificado: una IR mono no aporta direcciones. Validar contra un array real |
| 6 | **Validación conjunta en salas completas y rendimiento** | 338 pruebas automáticas. York, Hamilton, Audimax y BRAS CR1–CR4 | Una prueba D ciega con salas reservadas (BRAS CR2 y CR3 siguen reservadas). Escucha ciega. Coste por bloque en dispositivos reales |

## 5. Los tres objetivos principales

### 5.1 Emisión del altavoz: centro acústico y sincronización

**Hechos:**

- Mantener la colocación en la referencia mecánica y calcular aparte la fase por dirección (ensayo 31).
- Mover el emisor sin transformar su fase introduce dos veces el mismo retraso.
- El centro acústico depende de la frecuencia: en agudos queda hacia el tweeter, unos 28 mm detrás y entre 63 y 74 mm por encima del origen de BRAS (ensayo 33).
- El ajuste del ensayo 28 tocó el borde de su búsqueda, así que no puede convertirse en una corrección fija.

**Inconsistencias abiertas:**

1. Un único punto de emisión no reproduce el cruce. Hace falta un modelo de dos vías con filtro de cruce, o directividad compleja medida de las dos vías por separado.
2. **Sincronización:** el tiempo de emisión por dirección (`sourceFlight`) es experimental. El desfase del directo aplicado a todos los rebotes empeora la fase de 52,37° a 54,29° (ensayo 21).
3. La respuesta del equipo y la del emisor no se separan sin una referencia independiente de cada toma (Impedancia‑graves).
4. Falta el nivel absoluto: potencia acústica según ISO 3745.

**Datos independientes disponibles:** BRAS, con el Genelec 8020c y el dodecaedro, ambos complejos; y el sistema «front pole» documentado en el ensayo 33.

### 5.2 Impedancia compleja: fase real de los materiales

**Hechos:**

- Con fase nula el error de un rebote es de 1,831 dB; con JCA baja a 0,183 dB, usando parámetros de otras probetas de la misma familia.
- Una tabla de absorción por octavas deja la fase indeterminada, porque muchos coeficientes complejos comparten el mismo módulo.
- La frontera genérica (`phaseBoundary`) adopta una rama real cuando solo hay absorción.
- [Ensayo 39](../2026-12-19-ensayo39-fase-dispersion/): error de fase medido en tubo por clase de modelo: 5° con JCA de la misma familia, 8° con Miki y σ, 13° ajustado a la absorción, 24° con JCA de otra caracterización y 77° sin modelo de fase.
- [Ensayo 38](../2026-12-19-ensayo38-materiales-impedancia/): biblioteca de 55 materiales con impedancia compleja pasiva por capas (Miki, JCA, cámaras, láminas, perforados), módulo JS para el motor. La fase es de confianza alta en 8 materiales y baja en 21, ajustados a la absorción publicada.

**Frentes abiertos:**

1. Incidencia oblicua y reacción extendida frente a reacción local.
2. **Montaje:** cámara de aire, soporte y rejilla.
3. Materiales de sala sin parámetros JCA, como la lana de roca de Genesis 6.
4. El techo empeora en algunos casos.

**Mediciones independientes candidatas:**

- BRAS: factores de reflexión in situ por la técnica de sustracción de Mommertz y tubo ISO 10534‑2 para los materiales de RS1–RS7. [Ensayo 39](../2026-12-19-ensayo39-fase-dispersion/): los archivos de superficie solo conservan el módulo (absorción y dispersión). La impedancia sin procesar hay que pedírsela a los autores.
- Gaborit et al. (Zenodo 3967083): ya se usa para incidencia normal.
- Bases de parámetros JCA publicadas (APMR, Matelys) para obtener la fase desde los parámetros físicos y no desde α.
- Medidas p‑u in situ (Müller‑Trapet et al., JASA 2013, citada por BRAS) para el ángulo y el montaje.

### 5.3 Síntesis desde cero: pérdidas de cada trayectoria sin calibrar con la IR destino

**Hechos:**

- La geometría pura exagera 12,18 dB la energía de la llegada suelo–pared en Schiavoni.
- Calibrar con la fuente 1 la deja 5,30 dB por debajo (ensayo 28).
- La «geometría angular» apenas distingue el asiento correcto en fase: 88,76° frente a 86,61–92,50° con grupos equivocados.
- En York la energía de graves ya está desequilibrada a 40 ms; en 8 kHz la cola pierde energía con el tiempo.

**Frentes abiertos:**

1. **Presupuesto de pérdidas por trayectoria** a partir de:
   - divergencia;
   - aire, en función de temperatura y humedad;
   - material complejo por ángulo (§5.2);
   - tamaño finito de la superficie (Fresnel): placa de 1 m frente a pared;
   - difracción en aristas;
   - transmisión.

   Todo ello sin coeficientes ajustados a RT.
2. **Atribución:** separar suelo y pared cuando llegan juntos. Hacen falta receptores a distintas alturas.
3. **Cola desde la arquitectura:** salas acopladas (BRAS CR1 cambia de signo con la puerta) y la ruta FDN/SDN de §3.1, punto 3.
4. **Protocolo D estricto:** guardar las predicciones con su huella SHA‑256 antes de abrir la medida, como ya se hizo en Schiavoni, con salas reservadas.

**Restricción permanente:** los coeficientes «fitted» de BRAS y cualquier ajuste a la IR destino quedan prohibidos en esta prueba.

## 6. Reglas de trabajo que se mantienen

- Las carpetas del PC de Darri no se modifican: «Motor 2 privado», «Archivo experimental G2», «Dreamarri consolidada» y «Dreamarri datos». Solo se leen.
- El laboratorio G2 es privado. Este repositorio es **público**, así que aquí solo van resúmenes y código propio de estudios, nunca archivos del laboratorio ni datos de terceros.
- Cada estudio se registra con protocolo previo, contraejemplos y criterio de promoción. Una mejora media no basta para cambiar el motor.
