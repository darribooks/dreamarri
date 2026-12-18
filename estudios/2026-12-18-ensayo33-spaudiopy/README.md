# Ensayo 33 · spaudiopy, centro acústico y movimiento

Estudio del 18 de diciembre de 2026 para el motor G2 de Dreamarri, hecho en una sesión de Claude Code en la nube.
Informe completo: documento «Dreamarri G2: spaudiopy, centro acústico y movimiento» en Claude
(https://claude.ai/artifact/U6juKoGgrw6pksagfqTwsD).

## Resultados principales

- spaudiopy da los mismos resultados que SAF en el ajuste por armónicos esféricos; no está orientado a IA. Aporta el método SDM.
- Centro acústico del 8020c en agudos (8–16 kHz): unos 28 mm detrás y 63–74 mm por encima del origen de BRAS, hacia el tweeter. Ajustar desde ahí baja el error frontal a 16 kHz de 13,0 a 3,9 dB con orden 10.
- El error de fase trasero en agudos es de la medida (radiación a −20…−29 dB y fase discontinua entre direcciones a 1°), no del modelo.
- En el cruce (3,15 kHz) hay cancelaciones verticales de −15 dB a 30° hacia abajo: dos fuentes a 11 cm.
- El fundido entre IR reproduce la cancelación del ensayo 32 (−56,0 dB). Un retardo fraccionario variable con sinc de 8 coeficientes no cancela y se queda en 0,5 dB hasta 16 kHz.

## Contenido

| Archivo | Qué hace |
| --- | --- |
| herramientas/descargar_bras.py | Descarga de BRAS solo la directividad del Genelec 8020c en datos/ |
| herramientas/zip_remoto.py | Extrae un archivo de un zip remoto con peticiones Range (para no bajar 1,2 GB de BRAS) |
| herramientas/cargar_bras.py | Carga la directividad MPS del Genelec 8020c de BRAS (sistema «front pole») |
| experimentos/exp1_directividad.py | Ajuste por armónicos esféricos con spaudiopy (1.800 / 1.740 direcciones), origen BRAS frente a centro acústico |
| experimentos/exp2_dos_fuentes.py | Cruce: un punto frente a dos fuentes (woofer y tweeter), posiciones libres |
| experimentos/exp2b_dos_fuentes_rigidas.py | Igual, con la geometría real fija (11 cm en vertical) |
| experimentos/exp3_movimiento.py | Fundido entre IR (como tvconv) frente a retardo fraccionario variable |
| resultados/*.json | Resultados obtenidos el 18 de diciembre |

## Cómo ejecutarlo

Desde esta carpeta:

```
python -m venv .venv
.venv\Scripts\activate                 (Windows)
source .venv/bin/activate              (Linux o Mac)
pip install -r requirements.txt
python herramientas/descargar_bras.py
python experimentos/exp1_directividad.py datos/Genelec8020c_MPS_front_pole.csv resultados
python experimentos/exp2_dos_fuentes.py datos/Genelec8020c_MPS_front_pole.csv resultados
python experimentos/exp2b_dos_fuentes_rigidas.py datos/Genelec8020c_MPS_front_pole.csv resultados
python experimentos/exp3_movimiento.py resultados
```

Tiempos en la nube: 40 s el experimento 1, 4 min el 2, 25 s el 2b y 12 s el 3.

## Notas sobre los datos

- El CSV publicado repite su bloque de 64.442 direcciones dos veces: el cargador se queda con la primera.
- La banda de 25 Hz viene vacía (NaN).
- Los valores no están en Pa absolutos: se usan relativos al eje.
- Sistema «front pole» de BRAS: T es el ángulo desde el eje del altavoz (0 delante, 180 detrás); P gira en el plano frontal (0 arriba, 90 hacia +y). Origen: punto del frontal entre el borde del woofer y el tweeter; micrófono a 2 m.
