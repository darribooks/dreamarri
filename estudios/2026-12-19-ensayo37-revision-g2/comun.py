"""Rutas comunes del ensayo 37. Los datos de terceros no se publican: se buscan en `datos/` o en la
carpeta que indique la variable de entorno DREAMARRI_DATOS (ver datos/LEEME.md)."""
import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
RES = RAIZ / 'resultados'
RES.mkdir(exist_ok=True)
DATOS = Path(os.environ.get('DREAMARRI_DATOS', RAIZ / 'datos'))
GENELEC = DATOS / '8030C.npy'                    # Stärz, Budnik y Blau, Jade Hochschule, CC BY 4.0
HAMILTON = DATOS / 'hamilton-ortf.wav'           # D. T. Murphy, Universidad de York, CC BY 4.0
_E34 = RAIZ.parent / '2026-12-18-ensayo34-directividad' / 'resultados' / 'e0_desfase_anillo.npy'
DESFASE_ANILLO = _E34 if _E34.exists() else DATOS / 'e0_desfase_anillo.npy'   # resultado propio del ensayo 34
