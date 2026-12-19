"""Figura del ensayo 39 a partir de resultados/v1, v2 y v4 y de las tablas de BRAS (sin recalcular los ajustes)."""
import json, os, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

AQUI = Path(__file__).resolve().parents[1]
RES = AQUI / 'resultados'
sys.path.insert(0, str(Path(os.environ.get('BIBLIOTECA', AQUI.parent / '2026-12-19-ensayo38-materiales-impedancia'))))
from materiales import modelos as M  # noqa: E402

BRAS = Path(os.environ.get('BRAS_SUPERFICIES', AQUI / 'datos' / 'bras_superficies'))
ETIQ = [('A_jca_propio', 'JCA, parámetros propios'), ('A2_jca_familia', 'JCA, media de su familia'),
        ('C_miki_sigma', 'Miki, solo σ'), ('D_jca_simple_sigma', 'JCA simple, solo σ'),
        ('E_ajuste_a_alfa', 'Ajustado a la absorción'), ('B_biblioteca_melamina', 'JCA de otra caracterización'),
        ('F_admitancia_real', 'Sin fase (admitancia real)')]


def dibujar(estilo=None):
    if estilo:
        estilo()
    else:
        plt.rcParams.update({'font.size': 8, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 7, 'ytick.labelsize': 7,
                             'legend.fontsize': 7, 'legend.frameon': False, 'axes.spines.top': False,
                             'axes.spines.right': False, 'axes.titlelocation': 'left'})
    v1 = json.loads((RES / 'v1_fase_tubo.json').read_text())
    v2 = json.loads((RES / 'v2_rockfon_angulo.json').read_text())
    v4 = json.loads((RES / 'v4_dispersion_bras.json').read_text())
    fig = plt.figure(figsize=(6.5, 5.2))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1], width_ratios=[1.25, 1], hspace=0.62, wspace=0.42)
    a = fig.add_subplot(gs[0, :]); b = fig.add_subplot(gs[1, 0]); c = fig.add_subplot(gs[1, 1])
    AZUL, GRIS = '#1F5A96', '#7A7A7A'

    yy = np.arange(len(ETIQ))[::-1]
    for y, (k, nombre) in zip(yy, ETIQ):
        vals = [v1['probetas'][p][k]['fase_grados'] for p in v1['probetas'] if k in v1['probetas'][p]]
        mel = [v1['probetas'][p][k]['fase_grados'] for p in v1['probetas'] if k in v1['probetas'][p] and p.startswith('mel')]
        lan = [v1['probetas'][p][k]['fase_grados'] for p in v1['probetas'] if k in v1['probetas'][p] and p.startswith('glass')]
        a.scatter(mel, [y + 0.12] * len(mel), s=16, marker='o', color=AZUL, alpha=0.8, zorder=3)
        a.scatter(lan, [y - 0.12] * len(lan), s=18, marker='s', facecolor='white', edgecolor='#B5651D', lw=1.1, zorder=3)
        m = v1['resumen'][k]['fase_grados']
        a.plot([m, m], [y - 0.3, y + 0.3], color='black', lw=1.8, zorder=4)
        a.text(m * 1.12 if k != 'F_admitancia_real' else m * 0.88, y + 0.33, f'{m:.1f}°'.replace('.', ','), fontsize=7,
               ha='left' if k != 'F_admitancia_real' else 'right', va='bottom')
    a.set_xscale('log'); a.set_xlim(2, 150)
    a.xaxis.set_major_locator(FixedLocator([2, 5, 10, 20, 50, 100])); a.xaxis.set_major_formatter(FixedFormatter(['2', '5', '10', '20', '50', '100']))
    a.xaxis.set_minor_locator(NullLocator())
    a.set_yticks(yy); a.set_yticklabels([e for _, e in ETIQ]); a.set_ylim(-0.6, len(ETIQ) - 0.3)
    a.set_xlabel('Error angular medio del factor de reflexión (°), 200 Hz – 4 kHz')
    a.set_title('Fase en tubo: de 5° con JCA de la misma familia a 77° sin modelo de fase', loc='left')
    a.scatter([], [], s=16, marker='o', color=AZUL, label='Melamina (3 probetas)')
    a.scatter([], [], s=18, marker='s', facecolor='white', edgecolor='#B5651D', lw=1.1, label='Lana de vidrio (2)')
    a.plot([], [], color='black', lw=1.8, label='Media')
    a.legend(loc='upper right', handletextpad=0.3)

    leer = lambda th: np.loadtxt(BRAS / f'mat_RockFonSonarG_{th:02d}deg.csv', delimiter=',')
    fn = leer(0)[0]; pr = (fn >= 400) & (fn <= 10000)
    s = v2['jca_simple']['sigma_ajustada']
    mat = {'capas': [{'tipo': 'poroso_jca_simple', 'espesor': 0.02, 'sigma': s}], 'fondo': 'rigido'}
    cols = {0: GRIS, 30: '#8FB3D9', 45: '#4F81BD', 60: '#1F3F6E'}
    ffine = np.geomspace(400, 10000, 120)
    for th in (0, 30, 45, 60):
        b.scatter(fn[pr], leer(th)[1][pr], s=10, color=cols[th], zorder=3)
        if th == 0:
            y = M.respuesta(mat, ffine)['alfa0']
        else:
            R = M.reflexion(mat, ffine, np.array([np.radians(th)]))[:, 0]; y = 1 - np.abs(R) ** 2
        b.plot(ffine, y, color=cols[th], lw=1.2, label=f'{th}°' + (' (tubo, ajuste)' if th == 0 else ''))
    b.legend(loc='lower right', handlelength=1.2, borderaxespad=0.2)
    b.set_xscale('log'); b.set_xlim(380, 11000); b.set_ylim(0, 1.05)
    b.set_xticks([500, 1000, 2000, 5000, 10000]); b.set_xticklabels(['500', '1k', '2k', '5k', '10k']); b.xaxis.set_minor_locator(NullLocator())
    b.set_xlabel('Frecuencia (Hz)'); b.set_ylabel('α')
    b.set_title('RockFon: ángulos predichos desde 0°\n(error 0,088; con α(0°): 0,151)', loc='left')

    f0 = None; xs, ys = [], []
    for p in sorted(BRAS.glob('mat_*.csv')):
        h = v4['profundidades'].get(p.stem)
        if h is None:
            continue
        t = np.loadtxt(p, delimiter=',')
        xs += list(t[2]); ys += list(np.clip(0.5 * np.sqrt(h * t[0] / 343), 0.05, 0.99))
    c.plot([0, 1], [0, 1], color='#B0B0B0', lw=1, zorder=1)
    c.scatter(xs, ys, s=6, color=AZUL, alpha=0.5, zorder=2)
    c.set_xlim(0, 1.02); c.set_ylim(0, 1.02); c.set_aspect('equal')
    c.set_xlabel('s de BRAS'); c.set_ylabel('s de la regla')
    c.set_title(f'Dispersión: la regla reproduce\n{v4["superficies"]} superficies (error ≤ 0,0035)', loc='left')
    return fig, a, b, c


if __name__ == '__main__':
    fig, *_ = dibujar()
    fig.savefig(RES / 'ensayo39.png', dpi=300, bbox_inches='tight')
