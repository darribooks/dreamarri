"""Descarga de BRAS solo la directividad MPS del Genelec 8020c (51 MB comprimidos) en datos/,
sin bajar el zip completo de 1,2 GB. Datos: BRAS, TU Berlín, CC BY-SA 4.0.
Uso: python herramientas/descargar_bras.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import zip_remoto as z

URL = 'https://api-depositonce.tu-berlin.de/server/api/core/bitstreams/7ef363e4-e9b4-4c62-bfb7-b42339d3754f/content'
TAM = 1256424235  # bytes del zip «2_source_and_receiver_descriptions-Genelec_8020c.zip»
DESTINO = os.path.join(os.path.dirname(__file__), '..', 'datos', 'Genelec8020c_MPS_front_pole.csv')

if __name__ == '__main__':
    if os.path.exists(DESTINO):
        print('Ya existe:', os.path.normpath(DESTINO)); sys.exit()
    m = next(m for m in z.indice(URL, TAM) if m['name'].endswith('MPS_front_pole.csv'))
    n = z.extraer(URL, m, DESTINO)
    print(f'{n / 1e6:.1f} MB en', os.path.normpath(DESTINO))
