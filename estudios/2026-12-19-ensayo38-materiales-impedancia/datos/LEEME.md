# Datos de terceros (no se publican)

`alfa_publicada.json` guarda, por material, la absorción publicada por octavas (125 Hz – 4 kHz) con la que
se ajustan o contrastan los modelos. Son valores de manuales y tablas de terceros (citados en
`materiales/catalogo.py`, diccionario `FUENTES`), así que se quedan fuera del repositorio.

Formato: `{"id_material": {"alfa": {"125": α, "250": α, ...}, "fuente": "clave de FUENTES"}}`.

Con el archivo aquí (o con su ruta en la variable `DREAMARRI_ALFA`), `generar_todo.py` repite los ajustes y la
figura de contraste. Sin él, la biblioteca se regenera con los parámetros guardados en
`resultados/parametros_ajustados.json`.
