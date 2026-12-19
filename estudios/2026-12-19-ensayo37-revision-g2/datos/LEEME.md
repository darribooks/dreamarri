# Datos del ensayo 37

No se publican aquí. Colócalos en esta carpeta o indica otra con la variable `DREAMARRI_DATOS`.

| Archivo | Origen | Licencia | Lo usa |
|---|---|---|---|
| `8030C.npy` | Genelec 8030C, Stärz, Budnik y Blau, Jade Hochschule (doi:10.5281/zenodo.21486919), forma (72, 37, 10000), 44,1 kHz | CC BY 4.0 | V5, V6 |
| `hamilton-ortf.wav` | Mausoleo de Hamilton, Dr. Damian T. Murphy, AudioLab, Universidad de York (OpenAIR), estéreo ORTF, 48 kHz, 24 bits | CC BY 4.0 | V7 |

El desfase por anillo del 8030C (`e0_desfase_anillo.npy`) es un resultado propio del ensayo 34 y se
lee desde `../2026-12-18-ensayo34-directividad/resultados/`.

Huellas SHA-256 comprobadas:

- `8030C.npy`: `f40a5fcf6821d40287cbe2051cc83fe517b4bb6109b7ab56fdda8f4f9e247caa`

Para exportar geometría con `herramientas/exportar_geometria.py` hace falta la carpeta `bras` de BRAS
v3 (DOI 10.14279/depositonce-6726.3) y el lector `skp_mfc.py` del ensayo 36, que se busca en
`../2026-12-18-ensayo36-geometria-orientaciones/herramientas/` o en la ruta de la variable `SKP_MFC`.
