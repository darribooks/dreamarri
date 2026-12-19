# Datos del ensayo 39 (no se publican)

| Carpeta o archivo | Contenido | Origen | Licencia |
|---|---|---|---|
| `probetas.js`, `porousData.js` | R complejo en tubo (200–4000 Hz cada 4 Hz) y parámetros JCA de 3 probetas de melamina y 2 de lana de vidrio | Gaborit, Jaouen, Dazel y Göransson, doi:10.5281/zenodo.3967083; se leyeron de la conversión ya existente en la carpeta privada de G2 (`laboratorio/probetas.js`, `web/porousData.js`) | CC BY 4.0 |
| `gaborit-3967083.zip` | El `dataset.zip` original de ese registro de Zenodo (40 MB, md5 `a2706f38b7145dcd5b8ed168b935e1fc`). Lo usa V5 | ídem (copia en `E:\Dreamarri datos`) | CC BY 4.0 |
| `bras_superficies/` | Tablas de absorción y dispersión por tercios de BRAS (`3 Surface descriptions/_csv/initial_estimates`) | Aspöck et al., BRAS, doi:10.14279/depositonce-6726.3 (copia en `E:\Dreamarri datos\bras`) | la de BRAS |
| `bras_fichas/` | Fichas de superficie de BRAS (`_descr/*.txt`), con la profundidad característica | ídem | ídem |

Las rutas se pueden cambiar con `DREAMARRI_PROBETAS`, `GABORIT_ZIP`, `BRAS_SUPERFICIES` y `BRAS_FICHAS`. La biblioteca
del ensayo 38 se busca en `../2026-12-19-ensayo38-materiales-impedancia` o en `BIBLIOTECA`.

V5 comprueba que la conversión de G2 coincide con el original y que V1 sale idéntico leyendo solo el original. V5
funciona también sin la conversión: entonces se salta esa comparación.
