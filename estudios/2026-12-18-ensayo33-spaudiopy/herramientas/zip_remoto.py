"""Lee el índice de un zip remoto y extrae miembros con peticiones Range (sin bajar el zip entero)."""
import struct, subprocess, sys, zlib, os

def rango(url, a, b):
    return subprocess.run(['curl', '-sS', '-L', '-r', f'{a}-{b}', url], check=True, capture_output=True).stdout

def tam(url):
    h = subprocess.run(['curl', '-sS', '-L', '-I', url], check=True, capture_output=True, text=True).stdout
    return int([l for l in h.splitlines() if l.lower().startswith('content-length')][-1].split(':')[1])

def indice(url, n=None):
    n = n or tam(url)
    cola = rango(url, max(0, n - 70000), n - 1)
    i = cola.rfind(b'PK\x05\x06')
    _, _, _, _, total, cd_size, cd_off, _ = struct.unpack('<IHHHHIIH', cola[i:i + 22])
    j = cola.rfind(b'PK\x06\x06')  # ZIP64
    if j != -1:
        total, cd_size, cd_off = struct.unpack('<QQQ', cola[j + 32:j + 56])
    cd = rango(url, cd_off, cd_off + cd_size - 1)
    out, p = [], 0
    while p < len(cd) and cd[p:p + 4] == b'PK\x01\x02':
        (comp, _, _, _, csize, usize, nl, el, cl, _, _, _, hoff) = struct.unpack('<HHHIIIHHHHHII', cd[p + 10:p + 46])
        name = cd[p + 46:p + 46 + nl].decode('utf-8', 'replace')
        extra = cd[p + 46 + nl:p + 46 + nl + el]
        q = 0
        while q < len(extra):
            hid, hl = struct.unpack('<HH', extra[q:q + 4]); body = extra[q + 4:q + 4 + hl]; k = 0
            if hid == 1:
                if usize == 0xFFFFFFFF: usize = struct.unpack('<Q', body[k:k + 8])[0]; k += 8
                if csize == 0xFFFFFFFF: csize = struct.unpack('<Q', body[k:k + 8])[0]; k += 8
                if hoff == 0xFFFFFFFF: hoff = struct.unpack('<Q', body[k:k + 8])[0]
            q += 4 + hl
        out.append(dict(name=name, comp=comp, csize=csize, usize=usize, off=hoff))
        p += 46 + nl + el + cl
    return out

def extraer(url, m, destino):
    h = rango(url, m['off'], m['off'] + 29)
    nl, el = struct.unpack('<HH', h[26:30])
    start = m['off'] + 30 + nl + el
    data = rango(url, start, start + m['csize'] - 1)
    if m['comp'] == 8: data = zlib.decompressobj(-15).decompress(data)
    elif m['comp'] != 0: raise ValueError('compresión no soportada')
    os.makedirs(os.path.dirname(destino) or '.', exist_ok=True)
    open(destino, 'wb').write(data)
    return len(data)

if __name__ == '__main__':
    for m in indice(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None):
        print(f"{m['usize']/1e6:10.2f} MB  {m['name']}")
