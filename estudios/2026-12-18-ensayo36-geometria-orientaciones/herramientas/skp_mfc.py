"""Lector mínimo de archivos SketchUp clásicos (.skp v13–v20, contenedor MFC CArchive).

Código propio de Dreamarri. La disposición de los campos se tomó de la descripción
pública del formato del proyecto OpenSKP (MIT), sin copiar su código, y se
comprobó byte a byte contra los modelos de BRAS (SketchUp 2015, v15).

Solo lee lo necesario para acústica geométrica: materiales, capas, definiciones de
componentes, caras (plano, bucles de vértices, material delante/detrás), aristas,
grupos e instancias con su transformación.
"""
import struct

STR = b'\xff\xfe\xff'


class SkpError(ValueError):
    pass


class Reader:
    def __init__(self, data, version):
        self.d = data
        self.pos = 0
        self.ver = version
        self.n = 1          # contador de huecos MFC (0 = puntero nulo)
        self.slots = {}
        self.cls = {}

    # primitivas
    def u8(self):
        v = self.d[self.pos]; self.pos += 1; return v

    def u16(self):
        v = struct.unpack_from('<H', self.d, self.pos)[0]; self.pos += 2; return v

    def u32(self):
        v = struct.unpack_from('<I', self.d, self.pos)[0]; self.pos += 4; return v

    def f64s(self, n):
        v = struct.unpack_from('<%dd' % n, self.d, self.pos); self.pos += 8 * n; return v

    def raw(self, n):
        v = self.d[self.pos:self.pos + n]; self.pos += n; return v

    def peek16(self):
        return struct.unpack_from('<H', self.d, self.pos)[0]

    def utf16(self):
        m = self.raw(3)
        if m != STR:
            raise SkpError('cadena esperada en %d (%s)' % (self.pos - 3, m.hex()))
        n = self.u8()
        if n == 0xff:
            n = self.u16()
            if n == 0xffff:
                n = self.u32()
        return self.raw(2 * n).decode('utf-16le')

    # protocolo de objetos MFC
    def obj(self, expect=None):
        at = self.pos
        tag = self.u16()
        if tag == 0:
            return None
        if tag == 0xFFFF:
            self.u16()                        # esquema
            name = self.raw(self.u16()).decode('ascii')
            self.cls[self.n] = name
            self.slots[self.n] = ('class', name)
            self.n += 1
        elif tag == 0x7FFF:
            big = self.u32()
            if big & 0x80000000:
                name = self.cls[big & 0x7fffffff]
            else:
                return self.slots[big]
        elif tag & 0x8000:
            ci = tag & 0x7fff
            if ci not in self.cls:
                raise SkpError('clase %#x desconocida en %d' % (ci, at))
            name = self.cls[ci]
        else:
            return self.slots[tag]
        o = {'k': name, 'slot': self.n, 'at': at}
        self.slots[self.n] = o
        self.n += 1
        fn = PARSERS.get(name)
        if fn is None:
            raise SkpError('sin lector para %s en %d' % (name, at))
        fn(self, o)
        if expect and name not in expect:
            raise SkpError('se esperaba %s y llegó %s en %d' % (expect, name, at))
        return o

    def backref(self):
        t = self.u16()
        return self.u32() if t == 0x7FFF else t


# ---- clases ---------------------------------------------------------------
def preamble(r, o):
    o['attrs'] = r.obj()
    if r.ver >= 17:                          # máscara del identificador persistente
        mask = r.u8()
        for b in range(8):
            if mask >> b & 1:
                r.u8()


def drawbase(r, o):
    b = r.raw(8)
    o['mat'] = struct.unpack_from('<H', b, 0)[0]
    o['hidden'] = b[2]
    t = r.peek16()
    if t == 0x7FFF:
        r.u16(); o['layer'] = r.u32()
    elif t & 0x8000:
        o['layer'] = r.obj()
    else:
        o['layer'] = r.u16()


def p_vertex(r, o):
    preamble(r, o); o['xyz'] = r.f64s(3)


def p_edge(r, o):
    preamble(r, o); drawbase(r, o)
    o['v1'] = r.obj(); o['v2'] = r.obj(); o['curve'] = r.obj()
    for v in (o['v1'], o['v2']):
        if not (isinstance(v, dict) and v['k'] == 'CVertex'):
            raise SkpError('arista en %d con vértice inválido' % o['at'])


def p_edgeuse(r, o):
    preamble(r, o); o['edge'] = r.obj(); o['sense'] = r.u8(); o['loop'] = r.backref()
    if not (isinstance(o['edge'], dict) and o['edge']['k'] == 'CEdge'):
        raise SkpError('uso de arista en %d sin arista válida' % o['at'])


def p_loop(r, o):
    preamble(r, o); o['flags'] = r.raw(2); o['uses'] = []
    while r.peek16() != 0:
        o['uses'].append(r.obj())
    r.pos += 2


def p_face(r, o):
    preamble(r, o); drawbase(r, o)
    o['plane'] = r.f64s(4)
    n = r.u32()
    if n > 10000:
        raise SkpError('cara con %d bucles en %d' % (n, o['at']))
    o['loops'] = [r.obj() for _ in range(n)]
    o['backmat'] = r.u16()


def p_arc(r, o):
    preamble(r, o); r.raw(5); o['v'] = r.f64s(14)


def p_curve(r, o):
    preamble(r, o); r.u8(); o['n'] = r.u32()


def p_attrc(r, o):
    preamble(r, o); o['children'] = []
    while r.peek16() != 0:
        o['children'].append(r.obj())
    r.pos += 2


def typed(r, t):
    if t == 0: return None
    if t == 2: return r.u8()
    if t == 3: return struct.unpack('<h', r.raw(2))[0]
    if t == 4: return struct.unpack('<i', r.raw(4))[0]
    if t == 5: return struct.unpack('<f', r.raw(4))[0]
    if t in (6, 0x0c): return r.f64s(1)[0]
    if t == 7: return r.u8()
    if t == 8: return r.raw(4)
    if t == 9: return r.u32()
    if t == 0x0a: return r.utf16()
    if t == 0x0b: return [typed(r, r.u8()) for _ in range(r.u32())]
    if t in (0x11, 0x12): return r.f64s(3)
    raise SkpError('tipo de atributo %#x en %d' % (t, r.pos))


def p_attrn(r, o):
    preamble(r, o); r.raw(4); o['name'] = r.utf16(); o['e'] = {}
    while True:
        key = r.utf16()
        if key == '':
            break
        o['e'][key] = typed(r, r.u8())
    if r.ver >= 7:
        r.u32()


def p_ftc(r, o):
    preamble(r, o); r.u32(); r.f64s(24)
    for _ in range(2):
        r.f64s(4 * r.u32())
    r.u32(); r.u32()


def p_material(r, o):
    preamble(r, o); o['name'] = r.utf16()
    tipo = r.u16()
    if tipo == 0:                            # color liso
        o['color'] = r.raw(4)
    elif tipo == 1:                          # textura: imagen, escala, nombre y color medio
        r.u8(); o['dib'] = r.obj(); r.f64s(2); o['textura'] = r.utf16()
        o['color'] = r.raw(4); r.u8(); r.raw(4)
    else:
        raise SkpError('tipo de material %d sin soporte en %d' % (tipo, o['at']))
    if r.utf16():
        raise SkpError('material con cadena inesperada en %d' % o['at'])
    r.raw(17)                                # f64, f64 (opacidad), u8 (usa opacidad)


def p_layer(r, o):
    preamble(r, o); o['name'] = r.utf16(); r.raw(3)
    o['mname'] = r.utf16(); r.u16(); r.raw(4)
    if r.utf16():
        raise SkpError('capa con textura')
    r.raw(17); r.raw(4)


def p_instance(r, o):
    preamble(r, o); drawbase(r, o)
    o['defn'] = r.obj()
    o['xf'] = r.f64s(13)
    o['name'] = r.utf16()
    if r.ver >= 14:
        o['guid'] = r.raw(16)


def p_camera(r, o):
    o['v'] = r.f64s(11); r.u8(); o['fov'] = r.f64s(1)[0]; r.f64s(1)
    r.raw(34); r.utf16(); r.raw(33)


def p_dib(r, o):
    o['tipo'] = r.u32(); o['img'] = r.raw(r.u32())
    if o['tipo'] == 1:                       # JPEG: lleva un entero más tras la imagen
        r.u32()


def p_thumbnail(r, o):
    preamble(r, o); o['camera'] = r.obj(); o['dib'] = r.obj()


def p_definition(r, o):
    preamble(r, o)
    r.raw(22 if r.ver >= 17 else 20)
    nl = r.u32(); o['layers'] = []
    while len(o['layers']) < nl:
        x = r.obj()
        if x is not None:
            o['layers'].append(x)
    if r.u16() == 0x7FFF:
        r.u32()
    r.u32()
    o['ents'] = [r.obj() for _ in range(r.u32())]
    o['rels'] = [r.obj() for _ in range(r.u32())]
    r.u16()
    s = r.d.find(STR, r.pos, r.pos + 64)
    r.pos = s - 16
    o['guid'] = r.raw(16)
    o['name'] = r.utf16(); o['desc'] = r.utf16(); o['src'] = r.utf16(); r.u32()
    # hueco hasta la miniatura (comportamiento, es grupo...)
    t0 = r.pos
    for j in range(r.pos, r.pos + 96):
        tag = struct.unpack_from('<H', r.d, j)[0]
        if tag == 0xFFFF and r.d[j + 6:j + 16] == b'CThumbnail':
            break
        if tag & 0x8000 and tag != 0xFFFF and r.cls.get(tag & 0x7fff) == 'CThumbnail':
            break
    else:
        raise SkpError('miniatura no encontrada tras %d' % t0)
    gap = r.d[t0:j]
    o['is_group'] = len(gap) >= 4 and struct.unpack_from('<I', gap, len(gap) - 4)[0] == 1
    r.pos = j
    o['thumb'] = r.obj(expect=('CThumbnail',))


def p_cpoint(r, o):
    preamble(r, o); drawbase(r, o); o['v'] = r.f64s(6); r.u8()


def p_cline(r, o):
    preamble(r, o); drawbase(r, o); o['v'] = r.f64s(8); r.u32()


def p_font(r, o):
    preamble(r, o); o['name'] = r.utf16(); r.raw(7); o['alto'] = r.f64s(1)[0]


def p_text(r, o):
    """Rótulo: solo se salta (no interviene en la acústica)."""
    preamble(r, o); drawbase(r, o); o['font'] = r.obj()
    r.raw(16); tipo = r.u32(); r.u32()
    if tipo == 2:                            # rótulo pegado a una entidad (que puede ir aquí dentro)
        r.raw(24); o['ref'] = r.obj(); r.raw(6)
        o['pegado'] = r.obj()
        r.u32(); r.raw(48)
    s = r.d.find(STR, r.pos, r.pos + 256)
    if s < 0:
        raise SkpError('rótulo sin texto en %d' % o['at'])
    r.pos = s; o['texto'] = r.utf16(); r.raw(5)


PARSERS = {'CSkFont': p_font, 'CText': p_text, 'CConstructionPoint': p_cpoint, 'CConstructionLine': p_cline, 'CCamera': p_camera, 'CDib': p_dib, 'CThumbnail': p_thumbnail,
           'CComponentDefinition': p_definition,'CVertex': p_vertex, 'CEdge': p_edge, 'CEdgeUse': p_edgeuse, 'CLoop': p_loop,
           'CFace': p_face, 'CArcCurve': p_arc, 'CCurve': p_curve,
           'CAttributeContainer': p_attrc, 'CAttributeNamed': p_attrn,
           'CFaceTextureCoords': p_ftc, 'CMaterial': p_material, 'CLayer': p_layer,
           'CGroup': p_instance, 'CComponentInstance': p_instance}


# ---- lectura de un modelo completo ---------------------------------------
import re
import numpy as np

INCH = 0.0254


def _idx(d, pat):
    m = re.search(pat, d, re.S)
    return None if m is None else struct.unpack('<H', m.group(1))[0] & 0x7fff


def leer(path, version=None):
    """Devuelve el modelo: materiales, capas, definiciones y entidades raíz."""
    d = open(path, 'rb').read()
    if version is None:
        m = re.search(r'\{(\d+)\.', d[:200].decode('utf-16le', 'ignore'))
        if m is None or int(m.group(1)) >= 21:
            raise SkpError('versión no soportada (solo SketchUp 2013–2020)')
        version = int(m.group(1))
    r = Reader(d, version)
    i = d.find(b'\xff\xff\x0c\x00\x09\x00CMaterial')
    if i < 0:
        raise SkpError('sin materiales')
    pre = d[:i]
    an = _idx(pre, rb'([\x00-\x7f]\x80)\x00\x00\x00\x00\x00\x00\xff\xfe\xff')
    ac = _idx(pre, rb'([\x00-\x7f]\x80)\x00\x00' + struct.pack('<H', 0x8000 | an))
    r.cls = {ac: 'CAttributeContainer', an: 'CAttributeNamed'}
    th = d.find(b'CThumbnail')
    r.cls[struct.unpack_from('<H', d, th + 12)[0] & 0x7fff] = 'CCamera'
    m = re.search(rb'([\x00-\x7f]\x80)\x04\x00\x00\x00....\x89PNG', d, re.S)
    if m:
        r.cls[struct.unpack('<H', m.group(1))[0] & 0x7fff] = 'CDib'
    # hueco de CMaterial: el índice que usa el segundo material
    r.pos = i - 4
    nmat = r.u32()
    tmp = dict(r.__dict__)
    r.n = 0x7000
    r.obj()
    nxt = r.peek16()
    r.__dict__.update(tmp)
    r.cls = dict(tmp['cls']); r.slots = {}
    r.n = (nxt & 0x7fff) if (nmat > 1 and nxt & 0x8000) else None
    if r.n is None:
        raise SkpError('no se pudo fijar el contador de huecos')
    M = {'version': version}
    M['mats'] = [r.obj() for _ in range(nmat)]
    r.u32()
    M['layers'] = [r.obj() for _ in range(r.u32())]
    r.u16()
    M['defs'] = [r.obj(expect=('CComponentDefinition',)) for _ in range(r.u32())]
    M['root'] = [r.obj() for _ in range(r.u32())]
    M['end'] = r.pos
    return M


def _xf(xf):
    A = np.column_stack([xf[0:3], xf[3:6], xf[6:9]]) / xf[12]
    return A, np.array(xf[9:12]) / xf[12]


def _polys(face):
    out = []
    for L in face['loops']:
        pts = []
        for u in L['uses']:
            e = u['edge']
            a = e['v1'] if u['sense'] == 0 else e['v2']
            pts.append(a['xyz'])
        out.append(np.array(pts))
    return out


def caras(M, ocultas=True):
    """Lista de caras en metros: polígonos (exterior + huecos), normal, materiales y ruta."""
    nombre = {m['slot']: m['name'] for m in M['mats']}
    out = []

    def rec(ents, A, T, heredado, ruta):
        for e in ents:
            if not isinstance(e, dict):
                continue
            if e['k'] == 'CFace':
                if e['hidden'] and not ocultas:
                    continue
                n = A @ np.array(e['plane'][:3]); n /= np.linalg.norm(n)
                out.append({'polys': [(p @ A.T + T) * INCH for p in _polys(e)], 'n': n,
                            'mat': nombre.get(e['mat'] or heredado, ''),
                            'mat_detras': nombre.get(e['backmat'] or heredado, ''), 'ruta': ruta})
            elif e['k'] in ('CGroup', 'CComponentInstance'):
                A2, T2 = _xf(e['xf'])
                rec(e['defn']['ents'], A @ A2, A @ T2 + T, e['mat'] or heredado,
                    ruta + '/' + (e['defn']['name'] or e['name']))
    rec(M['root'], np.eye(3), np.zeros(3), 0, '')
    return out


def area(c):
    def a(p):
        s = np.zeros(3)
        for i in range(len(p)):
            s += np.cross(p[i], p[(i + 1) % len(p)])
        return 0.5 * abs(s @ c['n'])
    return a(c['polys'][0]) - sum(a(h) for h in c['polys'][1:])
