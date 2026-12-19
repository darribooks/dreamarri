"""Exporta la geometría de una sala BRAS (SketchUp) a OBJ + MTL + JSON listos para el motor.

Código propio. Lee el .skp con el lector del ensayo 36 (`skp_mfc.py`), se queda con las caras que
llevan material acústico de la sala (prefijo mat_CRn; los modelos de altavoz y cabeza quedan fuera)
y escribe:
  · <sala>.obj / .mtl  — triángulos agrupados por material (para mirar en Blender o cargar en G2);
  · <sala>.json        — cada cara exacta (contorno + huecos, normal, área, material), la tabla de
                          materiales con área total, absorción y dispersión por tercios de BRAS, y las
                          posiciones de fuentes y micrófonos de los SOFA de BRAS (solo posiciones).
Unidades: metros, eje z hacia arriba, el mismo sistema que los SOFA de BRAS. La normal guardada es
la del modelo: no siempre apunta hacia dentro de la sala (las caras pueden reflejar por los dos lados).

Uso:
  python exportar_geometria.py CR1|CR4 <carpeta_bras> <carpeta_salida>

Los archivos generados son datos de BRAS (DOI 10.14279/depositonce-6726.3) y no se suben al
repositorio.
"""
import json, os, sys
from pathlib import Path
import numpy as np
import h5py

AQUI = Path(__file__).resolve().parent
E36 = Path(os.environ.get('SKP_MFC', AQUI.parents[1] / '2026-12-18-ensayo36-geometria-orientaciones' / 'herramientas'))
sys.path.insert(0, str(E36))
import skp_mfc  # noqa: E402

SALAS = {
    'CR1': dict(carpeta='1_scene_descriptions-CR1/1 Scene descriptions/CR1 coupled rooms (laboratory and reverberation chamber)',
                skp='Geometry/rooms/CR1_DoorAngle1.skp', prefijo='mat_CR1', sin_material='mat_CR1_concrete',
                sofa=['RIRs/CR1_RIRs_DoorAngle1_Genelec8020c.sofa'], tablas='initial_estimates',
                nota='Puerta entre laboratorio y cámara en la posición 1. La pared sin material se asigna a hormigón, como en el recuento de BRAS.'),
    'CR4': dict(carpeta='1_scene_descriptions-CR4/1 Scene descriptions/CR4 large room (auditorium)',
                skp='Geometry/CR4_RIR_Genelec8020c.skp', prefijo='mat_CR4', sin_material=None,
                sofa=['RIRs/CR4_RIRs_Genelec8020c.sofa', 'RIRs/CR4_RIRs_Dodecahedron.sofa'], tablas='fitted_estimates',
                nota='CR4.skp (solo sala) no lo abre el lector; se usa el modelo con altavoces y se filtra por material de sala.'),
}


# ---------------- triangulación (contorno con huecos) ----------------
def _area2(p):
    x, y = p[:, 0], p[:, 1]
    return float(np.dot(x, np.roll(y, -1)) - np.dot(np.roll(x, -1), y))


def _cruza(a, b, c, d):
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return (o(a, b, c) * o(a, b, d) < -1e-14) and (o(c, d, a) * o(c, d, b) < -1e-14)


def _toca(a, b, p):
    """¿Está p sobre el segmento a–b (sin contar los extremos)?"""
    ab = np.subtract(b, a); ap = np.subtract(p, a)
    L2 = float(ab @ ab)
    if L2 == 0:
        return False
    t = float(ap @ ab) / L2
    return 1e-9 < t < 1 - 1e-9 and abs(ab[0] * ap[1] - ab[1] * ap[0]) <= 1e-9 * np.sqrt(L2)


def _puentear(ext, huecos):
    """Une cada hueco al contorno con un corte de ida y vuelta (polígono simple con aristas dobles)."""
    poly = [tuple(p) for p in ext]
    for h in sorted(huecos, key=lambda h: -h[:, 0].max()):
        h = [tuple(p) for p in h]
        im = int(np.argmax([p[0] for p in h]))
        M = h[im]
        aristas = [(poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly))]
        for hh in huecos:
            aristas += [(tuple(hh[i]), tuple(hh[(i + 1) % len(hh)])) for i in range(len(hh))]
        orden = sorted(range(len(poly)), key=lambda i: (poly[i][0] - M[0]) ** 2 + (poly[i][1] - M[1]) ** 2)
        puntos = set(poly) | {tuple(p) for hh in huecos for p in hh}
        j = next(i for i in orden
                 if not any(_cruza(M, poly[i], a, b) for a, b in aristas if poly[i] not in (a, b) and M not in (a, b))
                 and not any(_toca(M, poly[i], q) for q in puntos if q not in (M, poly[i])))
        anillo = h[im:] + h[:im] + [M]
        poly = poly[:j + 1] + anillo + poly[j:]
    return np.array(poly)


def _dentro(p, a, b, c):
    def s(p1, p2, p3):
        return (p1[0] - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (p1[1] - p3[1])
    d1, d2, d3 = s(p, a, b), s(p, b, c), s(p, c, a)
    return not ((d1 < -1e-12 or d2 < -1e-12 or d3 < -1e-12) and (d1 > 1e-12 or d2 > 1e-12 or d3 > 1e-12))


def _orejas(P):
    idx = list(range(len(P))); tri = []
    guarda = 0
    while len(idx) > 3 and guarda < 10 * len(P) ** 2:
        guarda += 1
        for k in range(len(idx)):
            i0, i1, i2 = idx[k - 1], idx[k], idx[(k + 1) % len(idx)]
            a, b, c = P[i0], P[i1], P[i2]
            if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) <= 1e-14:
                continue                                    # reflejo o colineal
            if any(_dentro(P[j], a, b, c) for j in idx
                   if j not in (i0, i1, i2) and tuple(P[j]) not in (tuple(a), tuple(b), tuple(c))):
                continue
            tri.append((i0, i1, i2)); idx.pop(k); break
        else:
            break
    if len(idx) == 3:
        tri.append(tuple(idx))
    return tri


def _franjas(anillos):
    """Respaldo robusto: franjas verticales entre abscisas de vértices, regla par-impar.
    Admite huecos que se tocan; deja vértices en T, sin efecto en área ni en acústica."""
    E = [(r[i], r[(i + 1) % len(r)]) for r in anillos for i in range(len(r))]
    xs = np.unique(np.round(np.concatenate([r[:, 0] for r in anillos]), 12))
    tri = []
    for x0, x1 in zip(xs[:-1], xs[1:]):
        xm = 0.5 * (x0 + x1)
        cortes = []
        for a, b in E:
            if (a[0] - xm) * (b[0] - xm) < 0:
                f = lambda x: a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])
                cortes.append((f(xm), f(x0), f(x1)))
        cortes.sort()
        for (ym0, y00, y10), (ym1, y01, y11) in zip(cortes[0::2], cortes[1::2]):
            A, B, C, D = (x0, y00), (x1, y10), (x1, y11), (x0, y01)
            tri += [(A, B, C), (A, C, D)]
    return tri


def triangular(polys, n):
    u = np.cross(n, [0, 0, 1.0])
    if np.linalg.norm(u) < 1e-6:
        u = np.cross(n, [1.0, 0, 0])
    u /= np.linalg.norm(u); v = np.cross(n, u)
    o = polys[0][0]
    P2 = [np.c_[(p - o) @ u, (p - o) @ v] for p in polys]
    ext = P2[0] if _area2(P2[0]) > 0 else P2[0][::-1]
    hs = [h if _area2(h) < 0 else h[::-1] for h in P2[1:]]
    alzar = lambda q: o + q[0] * u + q[1] * v
    area_real = _area2(ext) / 2 + sum(_area2(h) / 2 for h in hs)
    try:
        Q = _puentear(ext, hs) if hs else ext
        T = [(Q[a], Q[b], Q[c]) for a, b, c in _orejas(Q)]
    except StopIteration:
        T = []
    area_t = sum(abs(_area2(np.array(t))) / 2 for t in T)
    if abs(area_t - area_real) > 1e-9 * max(area_real, 1.0):
        T = _franjas([ext] + hs)
    return [tuple(alzar(np.asarray(q)) for q in t) for t in T]


# ---------------- exportación ----------------
def tabla_material(bras, cfg, mat):
    base = bras / '3_surface_descriptions/3 Surface descriptions/_csv'
    for sub in (cfg['tablas'], 'initial_estimates', 'fitted_estimates'):
        p = base / sub / f'{mat}.csv'
        if p.exists():
            a = np.loadtxt(p, delimiter=',')
            return dict(tabla=sub, frecuencias_hz=a[0].tolist(), absorcion=a[1].tolist(),
                        dispersion=a[2].tolist() if len(a) > 2 else None)
    return None


def posiciones(ruta):
    out = {}
    with h5py.File(ruta) as h:
        for k in ('SourcePosition', 'ListenerPosition', 'EmitterPosition', 'ReceiverPosition', 'MeasurementView'):
            if k in h:
                out[k] = np.round(np.squeeze(h[k][:]), 4).tolist()
        if 'MeasurementViewName' in h:
            out['MeasurementViewName'] = [bytes(r).decode(errors='ignore').strip('\x00 ') for r in h['MeasurementViewName'][:]]
    return out


def exportar(sala, bras, salida):
    cfg = SALAS[sala]; bras = Path(bras); salida = Path(salida); salida.mkdir(parents=True, exist_ok=True)
    raiz = bras / cfg['carpeta']
    M = skp_mfc.leer(raiz / cfg['skp'])
    caras = []
    for c in skp_mfc.caras(M):
        mat = c['mat']
        if cfg['sin_material'] and mat == '' and c['ruta'] == '':
            mat = cfg['sin_material']
        if mat.startswith(cfg['prefijo']):
            caras.append(dict(c, mat=mat))
    verts, vid, grupos, err = [], {}, {}, []
    def id_(p):
        k = tuple(np.round(p, 6))
        if k not in vid:
            vid[k] = len(verts) + 1; verts.append(k)
        return vid[k]
    json_caras, areas = [], {}
    for i, c in enumerate(caras):
        a = skp_mfc.area(c)
        tri = triangular(c['polys'], c['n'])
        at = sum(0.5 * np.linalg.norm(np.cross(q - p, r - p)) for p, q, r in tri)
        err.append(abs(at - a) / max(a, 1e-9))
        for p, q, r in tri:
            if np.dot(np.cross(q - p, r - p), c['n']) < 0:
                q, r = r, q
            grupos.setdefault(c['mat'], []).append((id_(p), id_(q), id_(r)))
        areas[c['mat']] = areas.get(c['mat'], 0.0) + a
        json_caras.append(dict(id=i, material=c['mat'], area_m2=round(a, 5), normal=np.round(c['n'], 6).tolist(),
                               contorno=np.round(c['polys'][0], 5).tolist(),
                               huecos=[np.round(h, 5).tolist() for h in c['polys'][1:]]))
    colores = np.array([[.62, .62, .60], [.80, .55, .35], [.45, .60, .78], [.70, .70, .45],
                        [.55, .75, .55], [.85, .85, .85], [.65, .40, .40], [.40, .70, .80]])
    mats = sorted(grupos)
    with open(salida / f'{sala}_sala.mtl', 'w') as fh:
        for k, m in enumerate(mats):
            fh.write(f'newmtl {m}\nKd {" ".join(f"{x:.2f}" for x in colores[k % len(colores)])}\n\n')
    with open(salida / f'{sala}_sala.obj', 'w') as fh:
        fh.write(f'# BRAS {sala}, solo superficies de la sala, metros, z hacia arriba\nmtllib {sala}_sala.mtl\n')
        for p in verts:
            fh.write('v %.6f %.6f %.6f\n' % p)
        for m in mats:
            fh.write(f'g {m}\nusemtl {m}\n')
            for t in grupos[m]:
                fh.write('f %d %d %d\n' % t)
    todo = np.array(verts)
    info = dict(
        sala=sala, origen=f'BRAS v3 (DOI 10.14279/depositonce-6726.3), {cfg["skp"]}', nota=cfg['nota'],
        unidades='m', ejes='z hacia arriba; mismo sistema que los SOFA de BRAS',
        caja_m=dict(min=todo.min(0).round(3).tolist(), max=todo.max(0).round(3).tolist()),
        caras=len(json_caras), triangulos=sum(len(g) for g in grupos.values()),
        error_area_triangulacion_max=float(max(err)),
        materiales={m: dict(area_m2=round(areas[m], 2), **(tabla_material(bras, cfg, m) or {})) for m in mats},
        area_total_m2=round(sum(areas.values()), 2),
        posiciones={Path(s).stem: posiciones(raiz / s) for s in cfg['sofa'] if (raiz / s).exists()},
        caras_detalle=json_caras)
    (salida / f'{sala}_sala.json').write_text(json.dumps(info, ensure_ascii=False))
    print(sala, 'caras', info['caras'], 'triángulos', info['triangulos'], 'área', info['area_total_m2'],
          'error área máx', f'{info["error_area_triangulacion_max"]:.2e}', 'caja', info['caja_m'])
    return info


if __name__ == '__main__':
    exportar(sys.argv[1], sys.argv[2], sys.argv[3])
