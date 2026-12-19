"""Figura de la biblioteca: validación por octavas y absorción estadística de materiales representativos."""
import json, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

REP = [('lana_roca_40_100', 'Lana de roca 100 mm'), ('melamina_50_jca', 'Melamina 50 mm'),
       ('microperforado_05_1pc_c100', 'Microperforado, cámara 100 mm'),
       ('resonador_membrana_4mm_c100', 'Resonador de membrana'),
       ('placa_yeso_tabique', 'Tabique de placa de yeso'), ('hormigon_liso', 'Hormigón liso')]


def dibujar(datos, estilo=None):
    if estilo:
        estilo()
    else:
        plt.rcParams.update({'font.size': 8, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 7,
                             'ytick.labelsize': 7, 'legend.fontsize': 8, 'legend.frameon': False,
                             'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlelocation': 'left'})
    by = {e['id']: e for e in datos['materiales']}
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.0, 3.4), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.38))
    pub, mod, aj = [], [], []
    for e in datos['materiales']:
        v = e['validacion']
        if v:
            pub += [min(p, 1) for p in v['alfa_publicada']]; mod += v['alfa_modelo']; aj += [v['ajustado']] * 6
    pub, mod, aj = map(np.array, (pub, mod, aj))
    a.plot([0, 1], [0, 1], color='#B0B0B0', lw=1, zorder=1)
    a.scatter(pub[aj], mod[aj], s=10, color='#1F5A96', alpha=0.7, label=f'Ajustados ({aj.sum() // 6} materiales)', zorder=2)
    a.scatter(pub[~aj], mod[~aj], s=22, marker='D', facecolor='white', edgecolor='#B5651D', lw=1.1,
              label=f'Predicciones ({(~aj).sum() // 6})', zorder=3)
    a.set_xlim(-0.03, 1.03); a.set_ylim(-0.03, 1.03); a.set_aspect('equal')
    a.set_xlabel('α publicada (sala reverberante)'); a.set_ylabel('α estadística del modelo')
    a.set_title('Error medio: ajustes 0,038;\npredicciones de porosos 0,128', loc='left')
    a.legend(loc='upper center', bbox_to_anchor=(0.45, -0.24), ncol=1, handletextpad=0.2, borderaxespad=0.1)

    cols = ['#7A4A1E', '#C0792B', '#1F5A96', '#5B8DB8', '#2E7D4F', '#6B6B6B']
    estilos = ['-', '--', '-', ':', '-', '--']
    yfin = []
    for (i, nombre), col, ls in zip(REP, cols, estilos):
        t = by[i]['tercios']
        f = np.array(t['f_centro']); y = np.array(t['alfa_est_banda'])
        b.plot(f, y, color=col, ls=ls, lw=1.4)
        yfin.append((y[-1], nombre, col))
    b.set_xscale('log'); b.set_xlim(18, 2.3e4); b.set_ylim(-0.02, 1.02)
    b.xaxis.set_major_locator(FixedLocator([31.5, 125, 500, 2000, 8000]))
    b.xaxis.set_major_formatter(FixedFormatter(['31,5', '125', '500', '2k', '8k']))
    b.xaxis.set_minor_locator(NullLocator())
    b.set_xticks([31.5, 125, 500, 2000, 8000, 20000]); b.set_xticklabels(['31,5', '125', '500', '2k', '8k', '20k'])
    # etiquetas a la derecha, separadas
    pos = sorted(yfin, key=lambda t: t[0])
    ys = []
    for y, _, _ in pos:
        y = max(y, 0.11, (ys[-1] + 0.085) if ys else 0.11)
        ys.append(y)
    exceso = ys[-1] - 0.97
    if exceso > 0:
        ys = [y - exceso for y in ys]
    for (y0, nombre, col), y in zip(pos, ys):
        b.text(1.03, y, nombre, color=col, fontsize=7, va='center', transform=b.get_yaxis_transform(), clip_on=False)
    b.set_xlabel('Frecuencia (Hz), tercios de octava'); b.set_ylabel('α estadística')
    b.set_title('Cada material lleva su respuesta de 20 Hz a 20 kHz', loc='left')
    return fig, a, b


if __name__ == '__main__':
    d = json.loads(Path(sys.argv[1]).read_text())
    fig, *_ = dibujar(d)
    fig.savefig(sys.argv[2], dpi=300, bbox_inches='tight')
