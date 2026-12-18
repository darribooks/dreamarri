"""Convierte el SOFA público del Genelec 8030C (Stärz, Budnik y Blau, Jade Hochschule, CC BY 4.0,
https://zenodo.org/records/21486919, archivo Genelec_8030C_SourceDirectivity.sofa) en la rejilla
datos/8030C.npy de 72 acimuts × 37 elevaciones × 10.000 muestras (pasos de 5°).
Uso: python herramientas/preparar_8030c.py ruta/al/Genelec_8030C_SourceDirectivity.sofa"""
import sys
from pathlib import Path
import numpy as np
import h5py

ruta = Path(sys.argv[1])
destino = Path(__file__).resolve().parents[1] / 'datos' / '8030C.npy'
with h5py.File(ruta) as f:
    assert f['Data.SamplingRate'][0] == 44100
    pos = f['ReceiverPosition'][:]
    # Los atributos dicen cartesianas, pero los valores son grados (acimut, elevación) y radio 1 m.
    a = np.rint(pos[:, 0] / 5).astype(int)
    e = np.rint((pos[:, 1] + 90) / 5).astype(int)
    assert np.allclose(pos[:, 0], a * 5) and np.allclose(pos[:, 1], e * 5 - 90) and np.allclose(pos[:, 2], 1)
    ir = f['Data.IR'][0]
    rejilla = np.empty((72, 37, ir.shape[-1]), np.float32)
    rejilla[a, e] = ir
np.save(destino, rejilla)
print('guardado', destino, rejilla.shape)
