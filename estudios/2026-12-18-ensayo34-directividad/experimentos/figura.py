"""Figura del ensayo 34 a partir de los resultados guardados."""
import json, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import db
R = Path(__file__).resolve().parents[1] / 'resultados'
e1 = json.loads((R / 'e1_orden_y_centro_corregida.json').read_text())
e2 = json.loads((R / 'e2_desde_meridianos.json').read_text())['8030C']['por_frecuencia']
f = np.array(e1['frecuencias'])
fig, ax = plt.subplots(1, 2, figsize=(12, 4.4), dpi=110)
for nombre, d, col in [('Tabla del motor (tercios + retardo)', e1['metodos']['tabla_motor'], '#b0413e'),
                       ('Solo H y V, complejo con centro', e2['mezcla_compleja_centro'], '#d08c2f'),
                       ('Esfera a 10°, armónicos orden 10 con centro', e1['metodos']['sh10_centro'], '#2f6db0')]:
    ax[0].semilogx(f, d['nmse_db'], 'o-', ms=3, color=col, label=nombre)
ax[0].axvspan(5500, 17000, color='#eee')
ax[0].text(6000, -24, 'fase de la medida\nno fiable', fontsize=8, color='#666')
ax[0].set(xlabel='Hz', ylabel='Error complejo normalizado (dB)', title='Direcciones no usadas · Genelec 8030C', ylim=(-30, 5))
ax[0].grid(alpha=.3, which='both'); ax[0].legend(fontsize=8, loc='upper left')
z = np.load(R / 'e3_asiento_central.npz')
m = z['f'] <= 8000
ax[1].semilogx(z['f'][m], db(z['verdad'][m]), color='k', lw=1.6, label='Medición en cada dirección')
for k, lab, col in [('motor_niveles', 'Motor actual (niveles, sin fase)', '#b0413e'),
                    ('meridianos_complejo', 'Solo H y V, complejo', '#d08c2f'), ('sh10', 'Armónicos orden 10', '#2f6db0')]:
    ax[1].semilogx(z['f'][m], db(z[k][m]), color=col, lw=1, alpha=.85, label=lab)
ax[1].set(xlabel='Hz', ylabel='dB', title='Estudio construido · oyente central · directo + 2 órdenes')
ax[1].grid(alpha=.3, which='both'); ax[1].legend(fontsize=8, loc='lower left')
from matplotlib.ticker import FixedLocator, FixedFormatter, NullFormatter
for a, t in [(ax[0], [250, 500, 1000, 2000, 4000, 8000, 16000]), (ax[1], [200, 500, 1000, 2000, 5000, 8000])]:
    a.xaxis.set_major_locator(FixedLocator(t)); a.xaxis.set_major_formatter(FixedFormatter([f'{x:g}' if x < 1000 else f'{x/1000:g}k' for x in t]))
    a.xaxis.set_minor_formatter(NullFormatter())
ax[0].set_title('Direcciones no usadas · Genelec 8030C (E1 y E2)')
fig.tight_layout()
fig.savefig(R / 'ensayo34.png')
print('ok')
