# dreamarri

Investigación acústica del motor de Dreamarri.

## Estudios

| Fecha | Estudio | Qué contiene |
| --- | --- | --- |
| 2026-12-19 | [Ensayo 39 · Fase medida, incidencia oblicua y dispersión](estudios/2026-12-19-ensayo39-fase-dispersion/) | Error de fase por clase de modelo frente a R complejo en tubo (5° con JCA contrastado, 8° con Miki y σ, 13° ajustado a la absorción, 77° sin fase); ángulos predichos desde 0° en el techo RockFon de BRAS; regla exacta de dispersión de BRAS; biblioteca de materiales v1.1 |
| 2026-12-19 | [Ensayo 38 · Biblioteca de materiales con impedancia compleja](estudios/2026-12-19-ensayo38-materiales-impedancia/) | 55 materiales de acústica, construcción y mobiliario con impedancia compleja, reflexión y absorción de 20 Hz a 20 kHz por tercios; referencia en Python y módulo JS para el motor; todos pasivos; contraste con la absorción publicada |
| 2026-12-19 | [Ensayo 37 · Revisión independiente de los estudios 34–41 de G2](estudios/2026-12-19-ensayo37-revision-g2/) | Recálculo con código propio: operador de 25 puntos, caja rígida, paso por eje, 8030C en reserva, dos cortes y T20 del mausoleo. Las cifras se sostienen; hallazgo: el oyente sin interpolar entre celdas añade unos 10° de fase. Incluye el exportador de salas BRAS a OBJ + JSON |
| 2026-12-18 | [Ensayo 36 · Geometría real de BRAS y directividad en salas medidas](estudios/2026-12-18-ensayo36-geometria-orientaciones/) | Lector propio de los .skp de BRAS (áreas iguales a las publicadas en CR1 y CR4); prueba de orientaciones del 8020c en CR1 y CR4: en nivel, la directividad explica el giro igual dentro y fuera de los meridianos; la fase no se puede validar por la colocación del altavoz |
| 2026-12-18 | [Ensayo 35 · Sala medida, RIR2FDN y teoría FDTD](estudios/2026-12-18-ensayo35-sala-fdn-teoria/) | Intento de validar la directividad fuera de meridianos en BRAS CR1 (bloqueado por la escena), qué parte de RIR2FDN depende de la IR y error R frente a D en la cola, contraste del motor de ondas con el marco de Hamilton (DAFx17) |
| 2026-12-18 | [Ensayo 34 · Directividad completa del altavoz](estudios/2026-12-18-ensayo34-directividad/) | Prioridad 1: armónicos esféricos con fase y centro acústico, reconstrucción desde polares H/V, efecto en una sala construida y coste en el motor JS |
| 2026-12-18 | [Mapa de frentes abiertos de G2](estudios/2026-12-18-mapa-frentes-g2/) | Objetivo del motor, nivel de cálculo actual, lectura de los PDF (FDN entrenables), prioridades 1–6 y los tres objetivos: emisión, impedancia compleja y síntesis desde cero |
| 2026-12-18 | [Ensayo 33 · spaudiopy, centro acústico y movimiento](estudios/2026-12-18-ensayo33-spaudiopy/) | Directividad del Genelec 8020c (BRAS) con spaudiopy, centro acústico, modelo de dos fuentes en el cruce y movimiento con retardo fraccionario frente a fundido de IR |
