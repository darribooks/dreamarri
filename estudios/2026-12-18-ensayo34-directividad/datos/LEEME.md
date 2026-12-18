# Datos del ensayo 34

Esta carpeta no se sube al repositorio. Para repetir el ensayo hay que poner aquí:

| Archivo | Cómo obtenerlo |
|---|---|
| `8030C.npy` | Descargar `Genelec_8030C_SourceDirectivity.sofa` de https://zenodo.org/records/21486919 (Stärz, Budnik y Blau, Jade Hochschule, CC BY 4.0) y ejecutar `python herramientas/preparar_8030c.py ruta/al/archivo.sofa` |
| `BRAS-8020-RS5.npz` | Subconjunto del laboratorio privado con respuestas al impulso del Genelec 8020c de BRAS (Aspöck et al., CC BY-SA 4.0, https://depositonce.tu-berlin.de/handle/11303/7506.3). `index` = 360·T + P en el sistema «front pole» (T desde el eje, P girando desde arriba hacia +y); `ir` = respuesta de 4.096 muestras a 44,1 kHz. Contiene los meridianos P = 0, 90, 180 y 270 cada 1° y parches fuera de ellos |
| `polar-cache/` | Polares horizontal y vertical del catálogo de Dreamarri (gráficos de Audio Science Review). Solo se usa en E2b |

El cargador del 8030C aplica la corrección de reloj por anillo calculada en E0 (`resultados/e0_desfase_anillo.npy`) cuando se pide `corregir=True`.
