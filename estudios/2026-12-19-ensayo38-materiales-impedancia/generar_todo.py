"""Regenera la biblioteca: ajustes, tablas, JSON, módulo de datos JS, documentación y figura.

Uso: python generar_todo.py            (necesita numpy, scipy y matplotlib)
Con datos/alfa_publicada.json (privado, de terceros) se repiten los ajustes y la figura de contraste;
sin él se usan los parámetros ajustados guardados en resultados/parametros_ajustados.json.
"""
import shutil, sys, tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from materiales import generar, documentar, figura, catalogo  # noqa: E402

RES = RAIZ / 'resultados'
if catalogo.ALFA_PUBLICADA:
    with tempfile.TemporaryDirectory() as tmp:
        privado = generar.generar(tmp, publico=False)
        shutil.copy(Path(tmp) / 'parametros_ajustados.json', RES / 'parametros_ajustados.json')
    fig, *_ = figura.dibujar(privado)
    fig.savefig(RES / 'biblioteca_materiales.png', dpi=300, bbox_inches='tight')
doc = generar.generar(RES, publico=True)
shutil.move(str(RES / 'materialesAcusticos.datos.js'), RAIZ / 'js' / 'materialesAcusticos.datos.js')
documentar.escribir(doc, RES / 'MATERIALES.md')
print(len(doc['materiales']), 'materiales; todos pasivos:', all(m['pasividad']['pasivo'] for m in doc['materiales']),
      '; ajustes repetidos:', bool(catalogo.ALFA_PUBLICADA))
