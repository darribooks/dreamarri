"""Catálogo de materiales de Dreamarri con su construcción, fuentes y absorción publicada.

Cada material define:
  id, nombre, grupo ('acustica' = productos y montajes de acondicionamiento acústico,
  'construccion' = acabados de obra corriente, 'mobiliario' = butacas y público, 'referencia'),
  aplicacion (pared, techo, suelo, ventana, tratamiento...), capas + fondo (ver modelos.py),
  ajuste: parámetros libres '$x' con [mínimo, máximo, inicial] que se ajustan a la absorción publicada,
  fuente_alfa: de dónde sale la absorción publicada por octavas que se usa para ajustar o contrastar.
  Esos valores son de terceros y no se publican en el repositorio: se leen de datos/alfa_publicada.json
  (o de la ruta de la variable DREAMARRI_ALFA) si existe. Sin ese archivo, los parámetros ajustados se
  toman de resultados/parametros_ajustados.json, que es un resultado propio. Confianza de la fase:
    'alta'  — JCA con parámetros de la misma familia de material contrastados con R complejo medido en tubo;
    'media' — modelo físico con parámetros de fabricante, de literatura sin contraste de fase o de diseño, o con un
              solo parámetro ajustado con sentido físico;
    'baja'  — parámetros efectivos ajustados a α de sala reverberante: el módulo está contrastado,
              la fase es la del modelo elegido.
"""

FUENTES = {
    'miki1990': 'Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", '
                'J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).',
    'db1970': 'M. E. Delany y E. N. Bazley, "Acoustical properties of fibrous absorbent materials", '
              'Applied Acoustics 3, 105–116 (1970).',
    'jca': 'D. L. Johnson, J. Koplik y R. Dashen, J. Fluid Mech. 176 (1987); Y. Champoux y J.-F. Allard, '
           'J. Appl. Phys. 70 (1991); J.-F. Allard y N. Atalla, Propagation of Sound in Porous Media, 2.ª ed., Wiley (2009).',
    'maa1998': 'D.-Y. Maa, "Potential of microperforated panel absorber", J. Acoust. Soc. Am. 104(5), 2861–2866 (1998).',
    'ballesteros2023': 'M. M. Ballesteros Villarreal, J. Brunskog y M. Bolberg, "Compilation of reference values in '
                       'selected porous materials for sound propagation in finite element modelling", Forum Acusticum '
                       '2023, DOI 10.61782/fa.2023.0635 (melamina: Kino y Ueno, Applied Acoustics 69, 2008).',
    'fabricantes_sigma': 'Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: '
                         '9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), '
                         'recopiladas por J. Schulz, jochenschulz.me.',
    'nrc761': 'Informe NRC IR-761 (National Research Council of Canada): fibra mineral M2, 44,2 kg/m³, '
              'resistividad 16 kPa·s/m² (citado en gearspace.com, hilo sobre resistividad al flujo).',
    'gaborit2020': 'M. Gaborit, L. Jaouen, O. Dazel y P. Göransson, "Statistical characterisation and responses of '
                   'acoustic screens and two-layers systems", Zenodo, doi:10.5281/zenodo.3967083 (CC BY 4.0): coeficiente de '
                   'reflexión complejo en tubo y parámetros JCA caracterizados de melamina y lana de vidrio.',
    'bras': 'L. Aspöck, F. Brinkmann, D. Ackermann, S. Weinzierl y M. Vorländer, BRAS – A Benchmark for Room Acoustical '
            'Simulation, DepositOnce, doi:10.14279/depositonce-6726.3 (fichas de superficie: profundidad característica).',
    'everest': 'F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption '
               'coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).',
    'sengpiel': 'E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.',
    'akustik_ua': 'Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik).',
    'sfu': 'Handbook for Acoustic Ecology, Simon Fraser University, "Absorption coefficient" (datos de W. Sabine, '
           'P. E. Sabine y V. O. Knudsen).',
}


# Resistividades (Pa·s/m²)
S_ROCA_32, S_ROCA_40, S_ROCA_50, S_ROCA_60 = 9500, 10300, 13800, 14300
S_VIDRIO_16 = 6900          # media entre 14 kg/m³ (5,8 k) y 18 kg/m³ (8,0 k) del mismo fabricante

# Melamina: media de tres probetas caracterizadas y medidas en tubo (Gaborit et al.). Validada en el ensayo 39:
# 5,35° de error angular medio de R dejando fuera cada probeta. La caracterización de Kino y Ueno (Ballesteros
# et al.) se conserva como variante: frente a esas mismas probetas da 24° (ensayo 39).
JCA_MELAMINA = dict(sigma=11367, phi=0.99, alfa_inf=1.0267, Lambda=91e-6, Lambda_p=155e-6)
JCA_MELAMINA_KINO = dict(sigma=10500, phi=0.995, alfa_inf=1.0059, Lambda=240e-6, Lambda_p=470e-6)
# Lana de vidrio densa (≈ 76 kPa·s/m², 49 mm): media de dos probetas de Gaborit et al., validada igual.
JCA_VIDRIO_DENSA = dict(sigma=76100, phi=0.97, alfa_inf=1.5, Lambda=30e-6, Lambda_p=64e-6)
JCA_VIDRIO_32 = dict(sigma=16800, phi=0.99, alfa_inf=1.01, Lambda=132e-6, Lambda_p=237e-6)
JCA_ROCA_160 = dict(sigma=88400, phi=0.97, alfa_inf=1.01, Lambda=190e-6, Lambda_p=480e-6)

# Superficies duras: capa porosa efectiva de 5 mm (JCA simple, pasiva) con σ y porosidad ajustadas.
PIEL = [{'tipo': 'poroso_jca_simple', 'espesor': 0.005, 'sigma': '$sigma', 'phi': '$phi'}]
AJ_PIEL = {'sigma': [1e4, 1e10, 1e7], 'phi': [1e-4, 0.95, 0.02]}


# Absorción propia de la superficie de un elemento que vibra (en paralelo con el modelo de masa).
SUPERFICIE = [{'capas': [{'tipo': 'poroso_jca_simple', 'espesor': 0.005, 'sigma': '$sigma_s', 'phi': '$phi_s'}],
               'fondo': 'rigido'}]
AJ_SUP = {'sigma_s': [1e4, 1e10, 1e7], 'phi_s': [1e-4, 0.95, 0.02]}


def poroso(sigma, e):
    return {'tipo': 'poroso_miki', 'espesor': e, 'sigma': sigma}


def jca(p, e):
    return dict(tipo='poroso_jca', espesor=e, **p)


def aire(e, particionada=False):
    return {'tipo': 'aire', 'espesor': e, 'particionada': particionada}


import json as _json
import os as _os
from pathlib import Path as _Path

_RUTA_ALFA = _Path(_os.environ.get('DREAMARRI_ALFA', _Path(__file__).resolve().parents[1] / 'datos' / 'alfa_publicada.json'))
ALFA_PUBLICADA = {}
if _RUTA_ALFA.exists():
    ALFA_PUBLICADA = {k: {int(o): a for o, a in v['alfa'].items()} for k, v in _json.loads(_RUTA_ALFA.read_text()).items()}

MATERIALES = [
    # ======================================================= referencia
    dict(id='rigido_ideal', nombre='Superficie rígida ideal', grupo='referencia', aplicacion='control',
         ideal='rigido', confianza='alta', fuentes=[], nota='ζ → ∞, R = 1. Para pruebas del motor.'),
    dict(id='absorbente_ideal', nombre='Absorbente ideal adaptado (ζ = 1)', grupo='referencia', aplicacion='control',
         ideal='absorbente', confianza='alta', fuentes=[],
         nota='R = 0 en incidencia normal; con reacción local la α estadística vale 8(1,5 − 2 ln 2) = 0,910.'),

    # ======================================================= acústica: porosos
    dict(id='lana_roca_40_50', nombre='Lana de roca 40 kg/m³, 50 mm, sobre pared', grupo='acustica', aplicacion='tratamiento',
         capas=[poroso(S_ROCA_40, 0.05)], fondo='rigido', confianza='media', fuentes=['fabricantes_sigma', 'miki1990']),
    dict(id='lana_roca_40_100', nombre='Lana de roca 40 kg/m³, 100 mm, sobre pared', grupo='acustica', aplicacion='tratamiento',
         capas=[poroso(S_ROCA_40, 0.10)], fondo='rigido', confianza='media', fuentes=['fabricantes_sigma', 'miki1990']),
    dict(id='lana_roca_60_50', nombre='Lana de roca 60 kg/m³, 50 mm, sobre pared', grupo='acustica', aplicacion='tratamiento',
         capas=[poroso(S_ROCA_60, 0.05)], fondo='rigido', confianza='media', fuentes=['fabricantes_sigma', 'miki1990']),
    dict(id='lana_roca_40_50_camara100', nombre='Lana de roca 40 kg/m³, 50 mm, separada 100 mm de la pared',
         grupo='acustica', aplicacion='tratamiento', capas=[poroso(S_ROCA_40, 0.05), aire(0.10)], fondo='rigido',
         confianza='media', fuentes=['fabricantes_sigma', 'miki1990']),
    dict(id='lana_roca_32_100_camara200', nombre='Lana de roca 32 kg/m³, 100 mm, con 200 mm de cámara (techo o nube)',
         grupo='acustica', aplicacion='techo', capas=[poroso(S_ROCA_32, 0.10), aire(0.20)], fondo='rigido',
         confianza='media', fuentes=['fabricantes_sigma', 'miki1990']),
    dict(id='trampa_graves_roca_200_camara100', nombre='Trampa de graves porosa: lana de roca 40 kg/m³, 200 mm + 100 mm de aire',
         grupo='acustica', aplicacion='tratamiento', capas=[poroso(S_ROCA_40, 0.20), aire(0.10)], fondo='rigido',
         confianza='media', fuentes=['fabricantes_sigma', 'miki1990']),
    dict(id='lana_vidrio_16_75', nombre='Lana de vidrio 16 kg/m³, 75 mm', grupo='acustica', aplicacion='tratamiento',
         capas=[poroso(S_VIDRIO_16, 0.075)], fondo='rigido', confianza='media', fuentes=['fabricantes_sigma', 'miki1990', 'akustik_ua'],
         fuente_alfa='akustik_ua'),
    dict(id='lana_vidrio_16_100', nombre='Lana de vidrio 16 kg/m³, 100 mm', grupo='acustica', aplicacion='tratamiento',
         capas=[poroso(S_VIDRIO_16, 0.10)], fondo='rigido', confianza='media', fuentes=['fabricantes_sigma', 'miki1990', 'akustik_ua'],
         fuente_alfa='akustik_ua'),
    dict(id='lana_vidrio_32_25_jca', nombre='Lana de vidrio 32 kg/m³, 25 mm (JCA)', grupo='acustica', aplicacion='tratamiento',
         capas=[jca(JCA_VIDRIO_32, 0.025)], fondo='rigido', confianza='media', fuentes=['ballesteros2023', 'jca', 'akustik_ua'],
         fuente_alfa='akustik_ua',
         nota='JCA de literatura sin contraste de fase propio. Contraste de absorción con lana de vidrio de 24 kg/m³ y 25 mm (densidad próxima, no idéntica).'),
    dict(id='lana_vidrio_32_50_jca', nombre='Lana de vidrio 32 kg/m³, 50 mm (JCA)', grupo='acustica', aplicacion='tratamiento',
         capas=[jca(JCA_VIDRIO_32, 0.05)], fondo='rigido', confianza='media', fuentes=['ballesteros2023', 'jca']),
    dict(id='lana_vidrio_48_50', nombre='Panel de lana de vidrio 48 kg/m³, 50 mm (tipo Owens Corning 703)', grupo='acustica',
         aplicacion='tratamiento', capas=[poroso(16000, 0.0508)], fondo='rigido',
         confianza='media', fuentes=['nrc761', 'miki1990', 'sengpiel'],
         fuente_alfa='sengpiel',
         nota='σ = 16 kPa·s/m² de una fibra mineral de 44 kg/m³ (densidad próxima al 703, 48 kg/m³). Predicción, sin ajuste.'),
    dict(id='lana_roca_160_40_jca', nombre='Panel rígido de lana de roca 160 kg/m³, 39 mm (JCA)', grupo='acustica',
         aplicacion='tratamiento', capas=[jca(JCA_ROCA_160, 0.039)], fondo='rigido', confianza='media',
         fuentes=['ballesteros2023', 'jca']),
    dict(id='melamina_25_jca', nombre='Espuma de melamina 25 mm (JCA)', grupo='acustica', aplicacion='tratamiento',
         capas=[jca(JCA_MELAMINA, 0.025)], fondo='rigido', confianza='alta', fuentes=['gaborit2020', 'jca']),
    dict(id='melamina_50_jca', nombre='Espuma de melamina 50 mm (JCA)', grupo='acustica', aplicacion='tratamiento',
         capas=[jca(JCA_MELAMINA, 0.05)], fondo='rigido', confianza='alta', fuentes=['gaborit2020', 'jca']),
    dict(id='melamina_100_jca', nombre='Espuma de melamina 100 mm (JCA)', grupo='acustica', aplicacion='tratamiento',
         capas=[jca(JCA_MELAMINA, 0.10)], fondo='rigido', confianza='alta', fuentes=['gaborit2020', 'jca']),
    dict(id='melamina_50_jca_kino', nombre='Espuma de melamina 50 mm (JCA, caracterización de Kino y Ueno)', grupo='acustica',
         aplicacion='tratamiento', capas=[jca(JCA_MELAMINA_KINO, 0.05)], fondo='rigido', confianza='media',
         fuentes=['ballesteros2023', 'jca'],
         nota='Variante: frente a las probetas de melamina medidas en tubo da 24° de error de fase (ensayo 39). Las melaminas varían entre fabricantes.'),
    dict(id='lana_vidrio_densa_49_jca', nombre='Lana de vidrio densa (≈ 76 kPa·s/m²), 49 mm (JCA medida)', grupo='acustica',
         aplicacion='tratamiento', capas=[jca(JCA_VIDRIO_DENSA, 0.0494)], fondo='rigido', confianza='alta',
         fuentes=['gaborit2020', 'jca']),
    dict(id='espuma_pu_25', nombre='Espuma de poliuretano 25 mm (1")', grupo='acustica', aplicacion='tratamiento',
         capas=[{'tipo': 'poroso_jca_simple', 'espesor': 0.0254, 'sigma': '$sigma'}], fondo='rigido',
         ajuste={'sigma': [2e3, 2e5, 1.5e4]}, confianza='baja', fuentes=['sengpiel', 'miki1990'],
         fuente_alfa='sengpiel',
         nota='σ efectiva: una capa infinita no reproduce la subida brusca medida en sala reverberante; no es la σ de la espuma.'),
    dict(id='espuma_pu_13', nombre='Espuma de poliuretano 13 mm (1/2")', grupo='acustica', aplicacion='tratamiento',
         capas=[{'tipo': 'poroso_jca_simple', 'espesor': 0.0127, 'sigma': '$sigma'}], fondo='rigido',
         ajuste={'sigma': [2e3, 3e5, 2e4]}, confianza='baja', fuentes=['sengpiel', 'miki1990'],
         fuente_alfa='sengpiel',
         nota='σ efectiva (ver espuma de 25 mm).'),

    # ======================================================= acústica: techos
    dict(id='techo_fibra_mineral_plenum', nombre='Techo registrable de fibra mineral 15 mm con plénum de 400 mm',
         grupo='acustica', aplicacion='techo', capas=[{'tipo': 'poroso_jca_simple', 'espesor': 0.015, 'sigma': '$sigma'}, aire(0.40)],
         fondo='rigido', ajuste={'sigma': [1e4, 1e6, 8e4]}, confianza='media', fuentes=['sengpiel', 'miki1990'],
         fuente_alfa='sengpiel',
         nota='Espesor y plénum supuestos (montaje habitual); resistividad ajustada a la absorción publicada.'),
    dict(id='placa_acustica_19_pegada', nombre='Placa acústica de fibra 19 mm (3/4") pegada al soporte', grupo='acustica',
         aplicacion='techo', capas=[{'tipo': 'poroso_jca_simple', 'espesor': 0.019, 'sigma': '$sigma'}], fondo='rigido',
         ajuste={'sigma': [5e3, 1e6, 3e4]}, confianza='baja', fuentes=['everest', 'miki1990'],
         fuente_alfa='everest',
         nota='σ efectiva; la placa real tiene fisuras y perforaciones que dan el máximo a 500–1000 Hz.'),

    # ======================================================= acústica: resonadores
    dict(id='microperforado_05_1pc_c50', nombre='Microperforado: orificios 0,5 mm, 1 %, chapa 0,5 mm, cámara 50 mm',
         grupo='acustica', aplicacion='tratamiento',
         capas=[{'tipo': 'perforado', 'espesor': 0.0005, 'diametro': 0.0005, 'porosidad': 0.01}, aire(0.05, True)],
         fondo='rigido', confianza='media', fuentes=['maa1998'], nota='Diseño: parámetros de un MPP típico, sin ajuste.'),
    dict(id='microperforado_05_1pc_c100', nombre='Microperforado: orificios 0,5 mm, 1 %, chapa 0,5 mm, cámara 100 mm',
         grupo='acustica', aplicacion='tratamiento',
         capas=[{'tipo': 'perforado', 'espesor': 0.0005, 'diametro': 0.0005, 'porosidad': 0.01}, aire(0.10, True)],
         fondo='rigido', confianza='media', fuentes=['maa1998']),
    dict(id='yeso_perforado_8_15pc', nombre='Placa de yeso perforada 12,5 mm (Ø 8 mm, 15 %) + 50 mm lana + plénum 200 mm',
         grupo='acustica', aplicacion='techo',
         capas=[{'tipo': 'perforado', 'espesor': 0.0125, 'diametro': 0.008, 'porosidad': 0.15},
                poroso(S_ROCA_40, 0.05), aire(0.15)], fondo='rigido', confianza='media',
         fuentes=['maa1998', 'fabricantes_sigma', 'miki1990'], nota='Diseño: montaje de techo continuo perforado.'),
    dict(id='madera_perforada_16_6pc', nombre='Tablero perforado 16 mm (Ø 8 mm, 6 %) + 50 mm lana + 50 mm aire',
         grupo='acustica', aplicacion='tratamiento',
         capas=[{'tipo': 'perforado', 'espesor': 0.016, 'diametro': 0.008, 'porosidad': 0.06},
                poroso(S_ROCA_40, 0.05), aire(0.05, True)], fondo='rigido', confianza='media',
         fuentes=['maa1998', 'fabricantes_sigma', 'miki1990'], nota='Resonador de Helmholtz de banda media-grave.'),
    dict(id='resonador_membrana_4mm_c100', nombre='Resonador de membrana: contrachapado 4 mm, cámara 100 mm con 50 mm de lana',
         grupo='acustica', aplicacion='tratamiento',
         capas=[{'tipo': 'lamina', 'masa': 2.4, 'r': 20.0}, aire(0.05, True), poroso(S_ROCA_40, 0.05)], fondo='rigido',
         confianza='media', fuentes=['miki1990'],
         nota='Diseño: masa 2,4 kg/m², resonancia en torno a 120 Hz; pérdidas del panel supuestas (20 Pa·s/m).'),
    dict(id='contrachapado_3mm_c75_lana', nombre='Contrachapado 3–4 mm sobre cámara de 75 mm con lana mineral', grupo='acustica',
         aplicacion='tratamiento', capas=[{'tipo': 'lamina', 'masa': 2.1, 'r': '$r'}, poroso(S_ROCA_40, 0.075)], fondo='rigido',
         paralelo=SUPERFICIE, ajuste={'r': [1.0, 3000.0, 100.0], **AJ_SUP}, confianza='media', fuentes=['akustik_ua', 'miki1990'],
         fuente_alfa='akustik_ua'),

    # ======================================================= textiles
    dict(id='cortina_pesada_plisada', nombre='Cortina pesada de terciopelo (610 g/m², plisada al 50 %) a 100 mm de la pared',
         grupo='construccion', aplicacion='pared', capas=[{'tipo': 'tela', 'masa': 1.22, 'resistencia': '$R'}, aire(0.10)],
         fondo='rigido', ajuste={'R': [50.0, 5000.0, 600.0]}, confianza='media', fuentes=['everest'],
         fuente_alfa='everest',
         nota='Masa por superficie proyectada (doble tela por el plisado); separación supuesta.'),
    dict(id='cortina_media_plisada', nombre='Cortina media de terciopelo (475 g/m², plisada al 50 %) a 100 mm de la pared',
         grupo='construccion', aplicacion='pared', capas=[{'tipo': 'tela', 'masa': 0.95, 'resistencia': '$R'}, aire(0.10)],
         fondo='rigido', ajuste={'R': [50.0, 5000.0, 600.0]}, confianza='media', fuentes=['everest'],
         fuente_alfa='everest'),
    dict(id='cortina_ligera_lisa', nombre='Cortina ligera de muletón (340 g/m²) lisa', grupo='construccion', aplicacion='pared',
         capas=[{'tipo': 'tela', 'masa': 0.34, 'resistencia': '$R'}, aire('$d')], fondo='rigido',
         ajuste={'R': [20.0, 5000.0, 400.0], 'd': [0.01, 0.2, 0.05]}, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='moqueta_gruesa_hormigon', nombre='Moqueta gruesa pegada sobre hormigón', grupo='construccion', aplicacion='suelo',
         capas=[{'tipo': 'poroso_jca_simple', 'espesor': 0.010, 'sigma': '$sigma'}], fondo='rigido', ajuste={'sigma': [5e3, 1e6, 5e4]},
         confianza='media', fuentes=['everest', 'miki1990'], 
         fuente_alfa='everest', nota='Espesor de pelo supuesto: 10 mm.'),
    dict(id='moqueta_sobre_fieltro', nombre='Moqueta gruesa sobre fieltro', grupo='construccion', aplicacion='suelo',
         capas=[{'tipo': 'poroso_jca_simple', 'espesor': '$d', 'sigma': '$sigma'}], fondo='rigido',
         ajuste={'d': [0.008, 0.04, 0.02], 'sigma': [3e3, 5e5, 3e4]}, confianza='baja', fuentes=['everest', 'miki1990'],
         fuente_alfa='everest'),
    dict(id='moqueta_fina', nombre='Moqueta fina de exterior/interior', grupo='construccion', aplicacion='suelo',
         capas=[{'tipo': 'poroso_jca_simple', 'espesor': 0.005, 'sigma': '$sigma'}], fondo='rigido', ajuste={'sigma': [5e3, 2e6, 6e4]},
         confianza='media', fuentes=['everest', 'miki1990'], 
         fuente_alfa='everest', nota='Espesor supuesto: 5 mm.'),

    # ======================================================= construcción: fábricas y revestimientos rígidos
    dict(id='hormigon_liso', nombre='Hormigón liso / terrazo', grupo='construccion', aplicacion='pared, suelo, techo',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['everest'],
         fuente_alfa='everest'),
    dict(id='hormigon_rugoso', nombre='Hormigón rugoso sin pintar', grupo='construccion', aplicacion='pared, techo',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['akustik_ua'],
         fuente_alfa='akustik_ua'),
    dict(id='bloque_hormigon_visto', nombre='Bloque de hormigón visto (poroso, sin pintar)', grupo='construccion', aplicacion='pared',
         capas=[{'tipo': 'poroso_jca_simple', 'espesor': '$d', 'sigma': '$sigma'}], fondo='rigido',
         ajuste={'d': [0.01, 0.2, 0.05], 'sigma': [5e3, 1e7, 1e5]}, confianza='baja', fuentes=['everest'],
         fuente_alfa='everest'),
    dict(id='bloque_hormigon_pintado', nombre='Bloque de hormigón pintado', grupo='construccion', aplicacion='pared',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['everest'],
         fuente_alfa='everest'),
    dict(id='ladrillo_visto', nombre='Ladrillo visto sin vidriar', grupo='construccion', aplicacion='pared',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='ladrillo_pintado', nombre='Ladrillo pintado', grupo='construccion', aplicacion='pared',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='enlucido_yeso_liso', nombre='Enlucido de yeso liso sobre fábrica', grupo='construccion', aplicacion='pared, techo',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='enlucido_rugoso', nombre='Enlucido rugoso sobre rastrel', grupo='construccion', aplicacion='pared, techo',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='marmol_baldosa', nombre='Mármol o baldosa cerámica vidriada', grupo='construccion', aplicacion='suelo, pared',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='linoleo_vinilo', nombre='Linóleo, vinilo o corcho pegado sobre hormigón', grupo='construccion', aplicacion='suelo',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['everest'],
         fuente_alfa='everest'),
    dict(id='parquet_pegado', nombre='Parqué pegado sobre hormigón', grupo='construccion', aplicacion='suelo',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='agua_hielo', nombre='Lámina de agua o hielo', grupo='construccion', aplicacion='suelo',
         capas=PIEL, fondo='rigido', ajuste=AJ_PIEL, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),

    # ======================================================= construcción: elementos que vibran
    dict(id='placa_yeso_tabique', nombre='Tabique de placa de yeso 12,5 mm a dos caras sobre montantes (cámara 89 mm vacía)',
         grupo='construccion', aplicacion='pared, techo',
         capas=[{'tipo': 'lamina', 'masa': 9.5, 'r': '$r'}, aire(0.089, True), {'tipo': 'lamina', 'masa': 9.5}],
         fondo='radiacion', paralelo=SUPERFICIE, ajuste={'r': [1.0, 2e4, 200.0], **AJ_SUP}, confianza='media', fuentes=['sengpiel'],
         fuente_alfa='sengpiel',
         nota='Masa (9,5 kg/m² por hoja) y cámara supuestas; pérdidas ajustadas; lo transmitido a la sala vecina cuenta como absorbido.'),
    dict(id='contrachapado_rastreles', nombre='Contrachapado 9,5 mm (3/8") sobre rastreles (cámara 50 mm)', grupo='construccion',
         aplicacion='pared', capas=[{'tipo': 'lamina', 'masa': 5.7, 'r': '$r'}, aire(0.05, True)], fondo='rigido',
         paralelo=SUPERFICIE, ajuste={'r': [1.0, 2e4, 150.0], **AJ_SUP}, confianza='media', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='suelo_madera_rastreles', nombre='Tarima de madera sobre rastreles (cámara 200 mm)', grupo='construccion',
         aplicacion='suelo, escenario', capas=[{'tipo': 'lamina', 'masa': 13.0, 'r': '$r', 'rigidez': '$s'}, aire(0.20, True)],
         fondo='rigido', paralelo=SUPERFICIE, ajuste={'r': [1.0, 2e4, 200.0], 's': [1e3, 1e8, 1e6], **AJ_SUP}, confianza='media', fuentes=['everest'],
         fuente_alfa='everest'),
    dict(id='vidrio_ventana_4mm', nombre='Ventana de vidrio simple 4 mm', grupo='construccion', aplicacion='ventana',
         capas=[{'tipo': 'lamina', 'masa': 10.0, 'r': '$r', 'rigidez': '$s'}], fondo='radiacion',
         paralelo=SUPERFICIE, ajuste={'r': [1.0, 3e4, 300.0], 's': [1e3, 1e8, 1e6], **AJ_SUP}, confianza='media', fuentes=['sengpiel'],
         fuente_alfa='sengpiel',
         nota='Masa del vidrio; rigidez de montaje, pérdidas y absorción de marco y juntas (capa en paralelo) ajustadas; lo que atraviesa la ventana cuenta como absorbido.'),
    dict(id='vidrio_grueso_6mm', nombre='Luna de vidrio 6 mm de gran tamaño', grupo='construccion', aplicacion='ventana',
         capas=[{'tipo': 'lamina', 'masa': 15.0, 'r': '$r', 'rigidez': '$s'}], fondo='radiacion',
         paralelo=SUPERFICIE, ajuste={'r': [1.0, 3e4, 300.0], 's': [1e3, 1e8, 1e6], **AJ_SUP}, confianza='media', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='doble_acristalamiento', nombre='Doble acristalamiento 3 + 10 + 3 mm', grupo='construccion', aplicacion='ventana',
         capas=[{'tipo': 'lamina', 'masa': 7.5, 'r': '$r', 'rigidez': '$s'}, aire(0.010), {'tipo': 'lamina', 'masa': 7.5}],
         fondo='radiacion', paralelo=SUPERFICIE, ajuste={'r': [1.0, 3e4, 300.0], 's': [1e3, 1e8, 1e6], **AJ_SUP}, confianza='media', fuentes=['akustik_ua'],
         fuente_alfa='akustik_ua'),

    # ======================================================= mobiliario y público (superficies equivalentes)
    dict(id='butacas_tapizadas_ocupadas', nombre='Butacas tapizadas ocupadas (superficie equivalente)', grupo='mobiliario',
         aplicacion='patio de butacas', capas=[{'tipo': 'poroso_miki', 'espesor': '$d', 'sigma': '$sigma'}], fondo='rigido',
         ajuste={'d': [0.05, 1.0, 0.3], 'sigma': [500.0, 1e5, 5e3]}, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel',
         nota='No es una pared: sirve para un contorno que represente la zona de público.'),
    dict(id='butacas_tapizadas_vacias', nombre='Butacas tapizadas vacías (superficie equivalente)', grupo='mobiliario',
         aplicacion='patio de butacas', capas=[{'tipo': 'poroso_miki', 'espesor': '$d', 'sigma': '$sigma'}], fondo='rigido',
         ajuste={'d': [0.05, 1.0, 0.3], 'sigma': [500.0, 1e5, 5e3]}, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='butacas_madera_vacias', nombre='Asientos de madera o metal vacíos (superficie equivalente)', grupo='mobiliario',
         aplicacion='patio de butacas', capas=[{'tipo': 'poroso_miki', 'espesor': '$d', 'sigma': '$sigma'}], fondo='rigido',
         ajuste={'d': [0.005, 1.0, 0.05], 'sigma': [20.0, 1e6, 3e4]}, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
    dict(id='bancos_madera_ocupados', nombre='Bancos de madera ocupados (superficie equivalente)', grupo='mobiliario',
         aplicacion='patio de butacas', capas=[{'tipo': 'poroso_miki', 'espesor': '$d', 'sigma': '$sigma'}], fondo='rigido',
         ajuste={'d': [0.05, 1.0, 0.3], 'sigma': [500.0, 1e5, 5e3]}, confianza='baja', fuentes=['sengpiel'],
         fuente_alfa='sengpiel'),
]

for _m in MATERIALES:
    if _m['id'] in ALFA_PUBLICADA:
        _m['alfa_publicada'] = ALFA_PUBLICADA[_m['id']]


# ----------------------------------------------------------------- dispersión
# Profundidad característica h (m) para el coeficiente de dispersión de BRAS, s = mín(0,99; máx(0,05; 0,5·√(h·f/c)))
# (regla deducida de todas sus fichas en el ensayo 39, error ≤ 0,0035). Origen: el material análogo de BRAS o,
# donde BRAS no tiene análogo, un valor asignado y marcado como tal. Las superficies ideales no dispersan.
_B = 'BRAS: '
PROFUNDIDAD = {
    'rigido_ideal': (0.0, 'ideal'), 'absorbente_ideal': (0.0, 'ideal'),
    'lana_roca_40_50': (0.001, _B + 'mat_CR1_absorber'), 'lana_roca_40_100': (0.001, _B + 'mat_CR1_absorber'),
    'lana_roca_60_50': (0.001, _B + 'mat_CR1_absorber'), 'lana_roca_40_50_camara100': (0.001, _B + 'mat_CR1_absorber'),
    'lana_roca_32_100_camara200': (0.001, _B + 'mat_CR1_absorber'), 'trampa_graves_roca_200_camara100': (0.001, _B + 'mat_CR1_absorber'),
    'lana_vidrio_16_75': (0.001, _B + 'mat_CR1_absorber'), 'lana_vidrio_16_100': (0.001, _B + 'mat_CR1_absorber'),
    'lana_vidrio_32_25_jca': (0.001, _B + 'mat_CR1_absorber'), 'lana_vidrio_32_50_jca': (0.001, _B + 'mat_CR1_absorber'),
    'lana_vidrio_48_50': (0.001, _B + 'mat_CR1_absorber'), 'lana_roca_160_40_jca': (0.001, _B + 'mat_CR1_absorber'),
    'melamina_25_jca': (0.001, _B + 'mat_CR1_absorber'), 'melamina_50_jca': (0.001, _B + 'mat_CR1_absorber'),
    'melamina_100_jca': (0.001, _B + 'mat_CR1_absorber'), 'melamina_50_jca_kino': (0.001, _B + 'mat_CR1_absorber'),
    'lana_vidrio_densa_49_jca': (0.001, _B + 'mat_CR1_absorber'),
    'espuma_pu_25': (0.001, _B + 'mat_CR1_absorber'), 'espuma_pu_13': (0.001, _B + 'mat_CR1_absorber'),
    'techo_fibra_mineral_plenum': (0.02, _B + 'mat_CR3_ceiling'), 'placa_acustica_19_pegada': (0.005, _B + 'mat_RockFonSonarG'),
    'microperforado_05_1pc_c50': (0.001, _B + 'mat_CR3_stagePanels'), 'microperforado_05_1pc_c100': (0.001, _B + 'mat_CR3_stagePanels'),
    'yeso_perforado_8_15pc': (0.002, _B + 'mat_CR4_whitePanels'), 'madera_perforada_16_6pc': (0.002, _B + 'mat_MDF12mm_plane'),
    'resonador_membrana_4mm_c100': (0.002, _B + 'mat_MDF12mm_plane'), 'contrachapado_3mm_c75_lana': (0.002, _B + 'mat_MDF12mm_plane'),
    'cortina_pesada_plisada': (0.05, 'asignada: pliegues de unos 5 cm'), 'cortina_media_plisada': (0.05, 'asignada: pliegues de unos 5 cm'),
    'cortina_ligera_lisa': (0.005, 'asignada: tela lisa'),
    'moqueta_gruesa_hormigon': (0.007, _B + 'mat_CR3_floor'), 'moqueta_sobre_fieltro': (0.007, _B + 'mat_CR3_floor'),
    'moqueta_fina': (0.003, _B + 'mat_CR2_floor'),
    'hormigon_liso': (0.004, _B + 'mat_CR4_concrete'), 'hormigon_rugoso': (0.005, _B + 'mat_CR2_concrete'),
    'bloque_hormigon_visto': (0.01, 'asignada: juntas y poros del bloque'), 'bloque_hormigon_pintado': (0.01, 'asignada: juntas del bloque'),
    'ladrillo_visto': (0.03, _B + 'mat_CR4_brickwall'), 'ladrillo_pintado': (0.03, _B + 'mat_CR4_brickwall'),
    'enlucido_yeso_liso': (0.006, _B + 'mat_CR2_plaster'), 'enlucido_rugoso': (0.05, _B + 'mat_CR3_structuredPlaster'),
    'marmol_baldosa': (0.01, _B + 'mat_Tiles'), 'linoleo_vinilo': (0.005, _B + 'mat_CR4_linoleum'),
    'parquet_pegado': (0.005, _B + 'mat_CR4_parquet'), 'agua_hielo': (0.001, 'asignada: superficie lisa'),
    'placa_yeso_tabique': (0.002, _B + 'mat_CR4_whitePanels'), 'contrachapado_rastreles': (0.03, _B + 'mat_CR4_woodPanels'),
    'suelo_madera_rastreles': (0.005, _B + 'mat_CR4_parquet'),
    'vidrio_ventana_4mm': (0.002, _B + 'mat_CR4_windows'), 'vidrio_grueso_6mm': (0.002, _B + 'mat_CR4_windows'),
    'doble_acristalamiento': (0.002, _B + 'mat_CR4_windows'),
    'butacas_tapizadas_ocupadas': (0.5, _B + 'mat_CR4_seating'), 'butacas_tapizadas_vacias': (0.5, _B + 'mat_CR4_seating'),
    'butacas_madera_vacias': (0.5, _B + 'mat_CR4_seating'), 'bancos_madera_ocupados': (0.5, _B + 'mat_CR4_seating'),
}

# ----------------------------------------------------------------- incertidumbre de la fase
# Error angular medio de R en tubo (200 Hz – 4 kHz, cinco probetas de Gaborit et al.) para cada clase de modelo,
# medido en el ensayo 39 (resultados/v1_fase_tubo.json de ese estudio).
CLASES_FASE = {
    'referencia': dict(grados=0.0, texto='superficie ideal'),
    'jca_validado': dict(grados=5.35, texto='JCA con parámetros de la misma familia contrastados en tubo'),
    'sigma_miki': dict(grados=7.78, texto='Miki con la resistividad del material'),
    'ajustado': dict(grados=12.71, texto='capa porosa ajustada solo a la absorción'),
    'jca_literatura': dict(grados=24.12, texto='JCA de otra caracterización publicada, sin contraste de fase propio '
                                               '(peor caso medido: melamina de Kino y Ueno frente a las probetas de Gaborit)'),
    'diseno': dict(grados=None, texto='construcción resonante de diseño (Maa, masa y cámara): sin medida de fase propia'),
}
CLASE_FASE_SIN_FASE = 77.49   # admitancia real deducida de α, como hace G2 hoy en superficies sin parámetros


def clase_fase(m):
    if m.get('ideal'):
        return 'referencia'
    tipos = {c['tipo'] for c in m.get('capas', [])}
    if 'poroso_jca' in tipos:
        return 'jca_validado' if 'gaborit2020' in m.get('fuentes', []) else 'jca_literatura'
    if 'ajuste' in m:
        return 'ajustado'
    if tipos & {'perforado', 'lamina', 'tela'}:
        return 'diseno'
    return 'sigma_miki'


for _m in MATERIALES:
    _m['profundidad'], _m['origen_profundidad'] = PROFUNDIDAD[_m['id']]
    _m['clase_fase'] = clase_fase(_m)
