"""Ensayo 36 · figura resumen (resultados/ensayo36.png). Matplotlib sin estilos externos."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parents[1]
R = RAIZ / 'resultados'
J4 = json.loads((R / 'a_orientaciones_CR4.json').read_text())
J1 = json.loads((R / 'a_orientaciones_CR1.json').read_text())
B = '2000-4000'


def dist(T, P):
    t, p = np.radians(T), np.radians(P)
    y, z = np.sin(t) * np.sin(p), np.sin(t) * np.cos(p)
    return np.degrees(np.minimum(np.arcsin(np.minimum(abs(y), 1)), np.arcsin(np.minimum(abs(z), 1))))


def seleccion(J):
    out = {'en': [], 'fuera': []}
    for c in J['casos']:
        if c['aislamiento'] < 0.9:
            continue
        rep = c['niveles_rms_db'].get('repeticion')
        if rep and max(rep.values()) > 0.5:
            continue
        d = float(np.max(dist(np.array(c['T']), np.array(c['P']))))
        if d < 5:
            out['en'].append(c)
        elif d >= 10:
            out['fuera'].append(c)
    return out


plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 7,
                     'ytick.labelsize': 7, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.titleweight': 'regular', 'savefig.dpi': 400, 'savefig.bbox': 'tight'})
G4 = seleccion(J4)
MOD = [('omni', 'omni', '#9A9A9A', 'o'), ('motor_niveles', 'niveles', '#3B7DD8', 's'),
       ('meridianos_complejo', 'compleja', '#C1272D', 'D')]
rng = np.random.default_rng(1)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(width_ratios=[1.45, 1], wspace=0.38))
xt, xl, SP, GAP = [], [], 1.3, 4.6
for gi, (g, nombre) in enumerate([('en', 'en meridianos'), ('fuera', 'fuera de meridianos')]):
    for mi, (m, lab, col, mk) in enumerate(MOD):
        x = gi * GAP + mi * SP
        v = np.array([c['niveles_rms_db'][m][B] for c in G4[g]])
        ax1.scatter(x + rng.uniform(-0.15, 0.15, len(v)), v, s=14, color=col, marker=mk, alpha=0.55, lw=0, zorder=2)
        ax1.plot([x - 0.3, x + 0.3], [np.median(v)] * 2, color='black', lw=1.8, zorder=3)
        xt.append(x); xl.append(lab)
    ax1.text(gi * GAP + SP, 9.6, '%s\nn = %d ventanas' % (nombre, len(G4[g])), ha='center', va='bottom', fontsize=8)
ax1.set_xticks(xt); ax1.set_xticklabels(xl)
ax1.set_ylim(0, 11.4); ax1.set_xlim(-0.7, GAP + 2 * SP + 0.7)
ax1.set_ylabel('error de nivel entre\norientaciones (dB RMS)')
ax1.set_title('CR4, 2–4 kHz: igual error dentro\ny fuera de los meridianos', loc='left')
ax1.text(-0.18, 1.02, 'a', transform=ax1.transAxes, fontweight='bold', fontsize=10)
cr1 = [c for c in J1['casos'] if c['aislamiento'] >= 0.85]
cats = MOD + [('repeticion', 'repetida', '#222222', '^')]
for i, (m, lab, col, mk) in enumerate(cats):
    v = np.array([(c['repeticion'] if m == 'repeticion' else c['metodos'][m])[B]['residuo_db'] for c in cr1])
    ax2.scatter(i + rng.uniform(-0.12, 0.12, len(v)), v, s=16, color=col, marker=mk, alpha=0.7, lw=0, zorder=2)
    ax2.plot([i - 0.25, i + 0.25], [np.median(v)] * 2, color='black', lw=1.8, zorder=3)
ax2.set_xticks(range(4)); ax2.set_xticklabels([c[1] for c in cats])
ax2.set_ylabel('residuo complejo (dB)'); ax2.set_ylim(-37, 0.5); ax2.set_xlim(-0.6, 3.6)
ax2.set_title('CR1, 2–4 kHz: la fase no la explica\nningún modelo (n = %d ventanas)' % len(cr1), loc='left')
ax2.text(0.02, 0.03, '↓ menor = mejor', transform=ax2.transAxes, fontsize=8, color='#6B6B6B')
ax2.text(-0.18, 1.02, 'b', transform=ax2.transAxes, fontweight='bold', fontsize=10)
fig.savefig(R / 'ensayo36.png')
