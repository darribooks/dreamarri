"""Escribe MATERIALES.md: índice, construcción, fuentes, validación y respuesta por tercio de cada material."""
from pathlib import Path

GRUPOS = {'acustica': 'Acondicionamiento acústico', 'construccion': 'Construcción y acabados',
          'mobiliario': 'Mobiliario y público', 'referencia': 'Referencia'}
CONF = {'alta': 'alta', 'media': 'media', 'baja': 'baja'}


def n(x, d=3):
    return f'{x:.{d}f}'.replace('.', ',')


def g(x):
    """Número con 3 cifras significativas y coma decimal; potencia de diez solo fuera de 0,001–100 000."""
    import math
    if x == 0:
        return '0'
    if abs(x) >= 1e5 or abs(x) < 1e-3:
        m, e = f'{x:.2e}'.split('e')
        return f'{m.replace(".", ",")}·10^{int(e)}'
    dec = max(0, 2 - int(math.floor(math.log10(abs(x)))))
    return f'{round(x, dec):.{dec}f}'.replace('.', ',')


def capa_txt(c, ajustados):
    def v(clave, unidad, escala=1.0, dec=None):
        val = c[clave] * escala
        txt = (n(val, dec) if dec is not None else g(val)) + (f' {unidad}' if unidad else '')
        return txt
    t = c['tipo']
    if t == 'poroso_miki':
        return f'Poroso (Miki): {v("espesor", "mm", 1e3, 1)}, σ = {v("sigma", "Pa·s/m²")}'
    if t == 'poroso_db':
        return f'Poroso (Delany–Bazley): {v("espesor", "mm", 1e3, 1)}, σ = {v("sigma", "Pa·s/m²")}'
    if t == 'poroso_jca':
        return (f'Poroso (JCA): {v("espesor", "mm", 1e3, 1)}, σ = {v("sigma", "Pa·s/m²")}, φ = {n(c["phi"], 3)}, '
                f'α∞ = {n(c["alfa_inf"], 4)}, Λ = {v("Lambda", "µm", 1e6, 0)}, Λ\' = {v("Lambda_p", "µm", 1e6, 0)}')
    if t == 'poroso_jca_simple':
        return (f'Poroso efectivo (JCA simple): {v("espesor", "mm", 1e3, 1)}, σ = {v("sigma", "Pa·s/m²")}, '
                f'φ = {g(c.get("phi", 0.95))}')
    if t == 'aire':
        return f'Cámara de aire {v("espesor", "mm", 1e3, 0)}' + (' particionada (reacción local)' if c.get('particionada') else '')
    if t == 'lamina':
        partes = [f'masa {g(c.get("masa", 0))} kg/m²']
        if c.get('r'): partes.append(f'r = {g(c["r"])} Pa·s/m')
        if c.get('r1'): partes.append(f'r₁ = {g(c["r1"])} Pa·s/m a 1 kHz')
        if c.get('rigidez'): partes.append(f'rigidez {g(c["rigidez"])} Pa/m')
        return 'Lámina: ' + ', '.join(partes)
    if t == 'tela':
        return f'Tela flexible porosa: masa {g(c["masa"])} kg/m², resistencia {g(c["resistencia"])} Pa·s/m'
    if t == 'perforado':
        return (f'Placa perforada: espesor {v("espesor", "mm", 1e3, 1)}, orificios Ø {v("diametro", "mm", 1e3, 1)}, '
                f'perforación {n(c["porosidad"] * 100, 1)} %')
    return str(c)


FONDO = {'rigido': 'pared rígida', 'radiacion': 'aire libre (lo transmitido cuenta como absorbido)'}


def escribir(doc, ruta):
    L = []
    L.append(f'# Biblioteca de materiales acústicos de Dreamarri · v{doc["version"]}\n')
    L.append('Impedancia compleja de superficie, reflexión y absorción de cada material, de 20 Hz a 20 kHz '
             'por tercios de octava. Generado por `materiales/documentar.py` a partir de `materiales_acusticos.json`.\n')
    L.append('## Convenciones\n')
    L.append(f'- Tiempo: {doc["convencion"]}. Para e^{{−iωt}}, conjugar.')
    a = doc['aire']
    L.append(f'- Aire: {n(a["T"], 0)} °C, {n(a["P0"] / 1000, 3)} kPa → ρ0 = {n(a["rho"], 4)} kg/m³, c0 = {n(a["c"], 2)} m/s, '
             f'ρ0·c0 = {n(a["Z0"], 2)} Pa·s/m.')
    L.append('- ζ = Zs/(ρ0·c0) en incidencia normal; Zs en Pa·s/m = ζ·ρ0·c0. Re ζ ≥ 0 en todos los materiales (pasivos).')
    L.append('- R0 = (ζ − 1)/(ζ + 1). α0 = 1 − |R0|². α est = absorción estadística (fórmula de Paris, 48 ángulos), '
             'con reacción extendida en las capas porosas y de aire no particionadas.')
    L.append(f'- Bandas: {doc["bandas"]}.\n')
    L.append('## Incertidumbre de la fase por clase de modelo\n')
    L.append('Error angular medio del factor de reflexión frente a medidas en tubo (200 Hz – 4 kHz, cinco probetas de '
             'melamina y lana de vidrio; ensayo 39):\n')
    L.append('| Clase | Qué es | Error de fase medido |')
    L.append('|---|---|---:|')
    for k, v in doc['clases_fase'].items():
        L.append(f'| `{k}` | {v["texto"]} | ' + (f'{n(v["grados"], 1)}°' if v['grados'] is not None else 'sin medida') + ' |')
    L.append(f'| — | admitancia real deducida de α (sin modelo de fase) | {n(doc["fase_sin_modelo_grados"], 1)}° |\n')
    L.append('En superficies duras (|R| ≈ 1) un error de fase pesa poco en la presión reflejada; donde más importa es en '
             'absorbentes y resonadores.\n')
    L.append('## Dispersión\n')
    L.append(f'{doc["dispersion"]}. Cada material indica su h y de qué superficie de BRAS sale o si es un valor asignado.\n')
    L.append('## Confianza\n')
    L.append('- **alta**: modelo físico con parámetros medidos publicados (JCA).')
    L.append('- **media**: modelo físico con parámetros de fabricante o de diseño, o con 1–2 parámetros ajustados con sentido físico.')
    L.append('- **baja**: parámetros efectivos ajustados a la α de sala reverberante. El módulo queda contrastado en 125 Hz – 4 kHz; '
             'la fase es la del modelo elegido y fuera de ese intervalo es extrapolación.\n')
    L.append('## Límites\n')
    L.append('- La α publicada viene de sala reverberante (muestras finitas, efecto de borde). Para porosos el modelo de capa infinita '
             'da del orden de 0,1–0,2 menos en 250–1000 Hz. Es una diferencia conocida, no un error de la tabla.')
    L.append('- Ventanas, tabiques y paneles: lo que se transmite cuenta como absorbido, como en la medida.')
    L.append('- Butacas y público: superficies equivalentes para representar una zona, no paredes reales.')
    L.append('- La dispersión sigue la regla de BRAS por profundidad característica: es una estimación, no una medida del material.')
    L.append('- No incluye la transmisión entre salas como dato aparte.\n')

    L.append('## Índice\n')
    L.append('| id | Material | Grupo | Uso | Confianza | α est 125 | 250 | 500 | 1k | 2k | 4k |')
    L.append('|---|---|---|---|---|---:|---:|---:|---:|---:|---:|')
    for m in doc['materiales']:
        o = dict(zip(m['octavas']['f'], m['octavas']['alfa_est']))
        L.append(f'| `{m["id"]}` | {m["nombre"]} | {GRUPOS[m["grupo"]]} | {m["aplicacion"]} | {m["confianza"]} | '
                 + ' | '.join(n(o[f], 2) for f in (125, 250, 500, 1000, 2000, 4000)) + ' |')
    L.append('')

    for gk, gn in GRUPOS.items():
        L.append(f'## {gn}\n')
        for m in [x for x in doc['materiales'] if x['grupo'] == gk]:
            L.append(f'### `{m["id"]}` · {m["nombre"]}\n')
            L.append(f'Uso: {m["aplicacion"]}. Confianza: **{m["confianza"]}**.' + (f' {m["nota"]}' if m['nota'] else '') + '\n')
            cf = doc['clases_fase'][m['clase_fase']]
            L.append(f'Clase de fase: `{m["clase_fase"]}` (' + (f'≈ {n(cf["grados"], 1)}° medidos en tubo' if cf['grados'] is not None else 'sin medida')
                     + f'). Profundidad característica: {n(m["profundidad"] * 1000, 0)} mm ({m["origen_profundidad"]}).\n')
            if m.get('ideal'):
                L.append('Superficie ideal: ' + ('ζ → ∞, R = 1.' if m['ideal'] == 'rigido' else 'ζ = 1, R0 = 0.') + '\n')
            else:
                c = m['construccion']
                L.append('Construcción, desde la sala:\n')
                for i, capa in enumerate(c['capas'], 1):
                    L.append(f'{i}. {capa_txt(capa, m["parametros_ajustados"])}')
                L.append(f'\nFondo: {FONDO[c["fondo"]]}.')
                for sup in c.get('paralelo', []):
                    L.append('En paralelo (absorción propia de la superficie): '
                             + '; '.join(capa_txt(x, None) for x in sup['capas']) + f' sobre {FONDO[sup["fondo"]]}.')
                if m['parametros_ajustados']:
                    L.append('\nParámetros ajustados: ' + ', '.join(f'{k} = {g(v)}' for k, v in m['parametros_ajustados'].items())
                             + ('. En el límite de búsqueda: ' + ', '.join(m['parametros_en_limite']) if m['parametros_en_limite'] else '') + '.')
                L.append('')
            if m['fuentes']:
                L.append('Fuentes: ' + '; '.join(doc['fuentes'][k] for k in m['fuentes']) + '\n')
            v = m['validacion']
            if v:
                tipo = 'ajuste' if v['ajustado'] else 'predicción (sin ajuste)'
                L.append(f'Contraste con la α publicada de {doc["fuentes"][v["fuente"]].split(",")[0]} ({tipo}; '
                         f'error medio {n(v["error_medio"], 3)}, máximo {n(v["error_max"], 3)}):\n')
                L.append('| Octava (Hz) | ' + ' | '.join(str(o) for o in v['octavas']) + ' |')
                L.append('|---|' + '---:|' * len(v['octavas']))
                if 'alfa_publicada' in v:
                    L.append('| α publicada | ' + ' | '.join(n(x, 2) for x in v['alfa_publicada']) + ' |')
                L.append('| α modelo | ' + ' | '.join(n(x, 2) for x in v['alfa_modelo']) + ' |')
                L.append('')
            t = m['tercios']
            L.append('<details><summary>Respuesta por tercio de octava</summary>\n')
            L.append('| f (Hz) | Re ζ | Im ζ | \\|R0\\| | ∠R0 (°) | α0 | α est (banda) | s |')
            L.append('|---:|---:|---:|---:|---:|---:|---:|---:|')
            for i, f in enumerate(t['f_nominal']):
                L.append(f'| {str(f).replace(".", ",")} | {g(t["zeta_re"][i])} | {g(t["zeta_im"][i])} | {n(t["R0_modulo"][i], 4)} | '
                         f'{n(t["R0_fase_grados"][i], 1)} | {n(t["alfa0"][i], 3)} | {n(t["alfa_est_banda"][i], 3)} | {n(t["dispersion"][i], 2)} |')
            L.append('\n</details>\n')
    Path(ruta).write_text('\n'.join(L))
    return len(L)
