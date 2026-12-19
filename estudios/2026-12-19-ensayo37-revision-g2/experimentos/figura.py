"""Figura del ensayo 37 a partir de resultados/v4, v5 y v8 (sin recalcular nada)."""
import json, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import RES


def dibujar(estilo=None):
    if estilo:
        estilo()
    v8 = json.loads((RES / 'v8_resumen.json').read_text())['filas']
    g = json.loads((RES / 'v5_8030c_reserva.json').read_text())
    v4 = json.loads((RES / 'v4_paso_por_eje.json').read_text())['casos']
    etiquetas = ['Dispersión a 6 celdas/λ (35)*', 'Área de la caja girada (34–35)', 'Caja rígida 80–290 Hz, fase (36)',
                 'Caja rígida 160–580 Hz, fase (36)', 'Caja rígida 160–580 Hz, nivel (36)', 'Fase entre asientos (41)',
                 '8030C, fase en reserva (40)*', '8030C, dos cortes → malla (37)']
    fig = plt.figure(figsize=(7.2, 4.6))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.15, 1], hspace=0.95, wspace=0.45, left=0.31, right=0.98, top=0.88, bottom=0.12)
    a = fig.add_subplot(gs[:, 0]); b = fig.add_subplot(gs[0, 1]); c = fig.add_subplot(gs[1, 1])
    AZUL, GRIS = '#1F5A96', '#7A7A7A'

    yy = np.arange(len(v8))[::-1]
    fc = [r['factor_codex'] for r in v8]; fp = [r['factor_propio'] for r in v8]
    for y_, u, v in zip(yy, fc, fp):
        a.plot([u, v], [y_, y_], color='#C8C8C8', lw=1, zorder=1)
    a.scatter(fc, yy, s=34, facecolor='white', edgecolor=GRIS, lw=1.2, zorder=2, label='Informe de Codex')
    a.scatter(fp, yy, s=30, marker='D', color=AZUL, zorder=3, label='Recálculo propio')
    a.set_xscale('log'); a.set_xlim(1.5, 90)
    a.xaxis.set_major_locator(FixedLocator([2, 5, 10, 20, 50])); a.xaxis.set_major_formatter(FixedFormatter(['2', '5', '10', '20', '50']))
    a.xaxis.set_minor_locator(NullLocator())
    a.set_yticks(yy); a.set_yticklabels(etiquetas); a.set_ylim(-0.7, len(v8) - 0.3)
    a.set_xlabel('Factor de mejora (antes / después)')
    a.set_title('El recálculo reproduce cada\nfactor de mejora (±16 %)', loc='left')
    a.legend(loc='lower right', handletextpad=0.3, borderaxespad=0.2)

    f = np.array(g['frecuencias'])
    series = [('Sin fase', g['omni'], GRIS, '--'), ('Orden 2', g['orden2_complejo'], '#5B8DB8', '-'),
              ('Orden 2 + reloj', g['orden2_complejo_reloj_corregido'], '#3E6E9E', ':'),
              ('Orden 3 + reloj', g['orden3_complejo_reloj_corregido'], AZUL, '-')]
    for nombre, s, col, ls in series:
        b.plot(f, s['fase_por_frecuencia'], color=col, ls=ls, lw=1.6 if nombre == 'Orden 3 + reloj' else 1.1, marker='o', ms=2.5)
    b.set_yscale('log'); b.set_ylim(0.8, 90)
    b.yaxis.set_major_locator(FixedLocator([1, 3, 10, 30])); b.yaxis.set_major_formatter(FixedFormatter(['1', '3', '10', '30']))
    b.yaxis.set_minor_locator(NullLocator())
    b.set_xlim(190, 680); b.set_xticks([200, 300, 400, 500])
    yfin = {'Sin fase': 56.9, 'Orden 2': 6.6, 'Orden 2 + reloj': 3.9, 'Orden 3 + reloj': 2.0}
    for nombre, s, col, ls in series:
        b.text(508, yfin[nombre], nombre, color=col if nombre != 'Sin fase' else '#6B6B6B', fontsize=7, va='center')
    b.set_xlabel('Frecuencia (Hz)'); b.set_ylabel('Error de fase (°)')
    b.set_title('8030C: orden 2, 4,25°;\norden 3 + reloj, 2,71°', loc='left')

    cats = ['Sala\nredondeada', 'Por eje', 'Por eje, sin\ninterpolar']
    vals = [[r['redondeada']['fase_grados'] for r in v4], [r['por_eje']['fase_grados'] for r in v4],
            [r['por_eje_oyente_sin_interpolar']['fase_grados'] for r in v4]]
    rng = np.random.default_rng(3)
    for i, v in enumerate(vals):
        col = AZUL if i == 1 else GRIS
        c.scatter(i + rng.uniform(-0.12, 0.12, len(v)), v, s=16, color=col, alpha=0.8, zorder=2)
        c.plot([i - 0.22, i + 0.22], [np.median(v)] * 2, color='black', lw=1.8, zorder=3)
    c.set_xticks(range(3)); c.set_xticklabels(cats); c.set_xlim(-0.5, 2.5); c.set_ylim(-2, 46)
    c.set_ylabel('Error de fase (°)')
    c.set_title('Paso por eje: lo que queda\nes situar al oyente', loc='left')
    return fig, a, b, c


if __name__ == '__main__':
    fig, *_ = dibujar()
    fig.savefig(RES / 'ensayo37.png', dpi=300, bbox_inches='tight')
