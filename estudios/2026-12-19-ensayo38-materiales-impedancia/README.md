# Ensayo 38 · Biblioteca de materiales con impedancia compleja

**Qué es.** Hay 57 materiales listos para el motor, cada uno con su impedancia de superficie compleja,
su coeficiente de reflexión, su absorción normal y estadística y su dispersión, de 20 Hz a 20 kHz por tercios de
octava. Versión 1.1.0: el [ensayo 39](../2026-12-19-ensayo39-fase-dispersion/) contrastó la fase con medidas de tubo,
cambió la melamina y añadió la dispersión y la incertidumbre de fase de cada material.

- **Acondicionamiento acústico (27):** lanas de roca y de vidrio, melamina, espumas, techos registrables,
  microperforados, placas perforadas, resonadores de membrana y trampas de graves.
- **Construcción y acabados (24):** hormigón, bloque, ladrillo, enlucidos, mármol, linóleo, parqué, tarima
  sobre rastreles, tabique de placa de yeso, ventanas, cortinas y moquetas.
- **Mobiliario (4):** butacas y bancos.
- **Referencia (2):** rígido ideal y absorbente adaptado.

La biblioteca está en código propio: una referencia en Python y un módulo JS sin dependencias para el motor
de G2, que la reproduce con una diferencia menor que 10⁻⁶.

![Biblioteca](resultados/biblioteca_materiales.png)

Figura: (a) α estadística del modelo frente a la α publicada (sala reverberante) por octavas de 125 Hz a 4 kHz.
Los puntos azules son los 33 materiales con parámetros ajustados a esa α; los rombos, las cuatro lanas que
se predicen solo con su resistividad o sus parámetros JCA, sin ajuste. (b) α estadística por tercios de
octava de seis materiales representativos.

## Cómo usarla en el motor

```js
import * as MA from './js/materialesAcusticos.js';

MA.listarMateriales({ grupo: 'construccion' });     // [{id, nombre, grupo, aplicacion, confianza}]
MA.impedancia('lana_roca_40_50', 250);             // ζ = Zs/(ρ0·c0), incidencia normal → {re, im}
MA.impedanciaPa('lana_roca_40_50', 250);           // Zs en Pa·s/m: 273,9 − 1363,1 j
MA.reflexion('vidrio_ventana_4mm', 125, Math.PI/4); // R(f, θ) complejo, reacción extendida donde aplica
MA.alfaEstadistica('placa_yeso_tabique', 2000);    // fórmula de Paris
MA.tablaTercios('melamina_50_jca');                // tabla precalculada 20 Hz – 20 kHz
MA.alfaOctavas('placa_yeso_tabique');              // 63 Hz – 8 kHz, para el trazador por bandas
MA.dispersion('ladrillo_visto', 2000);             // coeficiente de dispersión (regla de BRAS)
MA.incertidumbreFase('melamina_50_jca');           // {clase: 'jca_validado', grados: 5.35, …}
```

Las funciones evalúan el modelo a cualquier frecuencia, así que sirven para ajustar los filtros de pared de la
malla de ondas con la resolución que haga falta. Las tablas vienen precalculadas en
`js/materialesAcusticos.datos.js` (el mismo contenido que `resultados/materiales_acusticos.json`). Se aceptan
también construcciones propias con los mismos tipos de capa. La prueba es `node js/prueba_materiales.mjs`.

## Modelos

Cada material es una construcción por capas, desde la sala hasta el fondo, resuelta con matrices de
transferencia. La convención es e^{+jωt}; para e^{−iωt}, se conjuga.

| Capa | Modelo |
|---|---|
| Poroso fibroso | Miki (1990), con la resistividad del fabricante |
| Poroso con parámetros medidos | Johnson–Champoux–Allard |
| Poroso efectivo (ajustes, superficies duras) | JCA con longitudes deducidas de σ: pasivo en todo el rango |
| Cámara de aire | Propagación con incidencia oblicua, o particionada (reacción local) |
| Placa perforada y microperforada | Maa (1998), con corrección de extremo por interacción entre orificios |
| Lámina (vidrio, placa de yeso, tablero) | Masa + pérdidas + rigidez de montaje |
| Tela (cortinas) | Lámina porosa flexible: jωm·R/(R + jωm) |

El fondo puede ser una pared rígida o aire libre. Con aire libre (ventanas y tabiques), lo transmitido cuenta
como absorbido, igual que en la medida. A los elementos que vibran se les suma en paralelo una capa efectiva
para la absorción propia de su superficie (poros, pintura, juntas), que el modelo de masa no da. Sin ella,
un tabique de placa de yeso tendría α ≈ 0 en agudos frente al 0,07–0,09 medido.

## Contraste

- **33 materiales ajustados** (1–4 parámetros cada uno): la α del modelo difiere de la publicada en 0,038
  de media por octava. El peor punto es de 0,327: una placa acústica cuyo máximo a 500–1000 Hz no reproduce una
  capa homogénea.
- **4 lanas predichas sin ajuste:** la diferencia es de 0,128 de media. El modelo de capa infinita da
  menos absorción que la sala reverberante en 250–1000 Hz, como es habitual, porque la muestra de ensayo es
  finita y tiene efecto de borde.
- **Pasividad:** Re ζ ≥ 0,0107 y |R| ≤ 1 en todos los materiales, de 10 Hz a 20 kHz y con incidencia oblicua.
  Miki y Delany–Bazley dejan de ser pasivos fuera de su intervalo de validez (capas finas con σ muy alta). Por
  eso las capas ajustadas usan JCA.
- **Confianza de la fase:** alta en 6 materiales (4 con JCA contrastado en tubo y 2 de referencia), media en 30 y
  baja en 21. Cada material lleva su clase de modelo con el error de fase medido en tubo en el ensayo 39: unos 5°
  con JCA contrastado, 8° con Miki y σ, 13° ajustado a la absorción y hasta 24° con un JCA de literatura sin
  contrastar. En los ajustados, lo que cae fuera de 125 Hz – 4 kHz es extrapolación del modelo.

`resultados/MATERIALES.md` documenta cada material: construcción, parámetros, fuentes, contraste y tabla
por tercio (Re ζ, Im ζ, |R0|, fase de R0, α0 y α estadística).

## Relación con el motor actual

En la versión consolidada, `assemblyInputImpedance` suma en serie las impedancias de cada capa. Además, la capa
porosa ya supone un fondo rígido detrás. Con lana sobre cámara de aire, eso no equivale a trasladar la
impedancia a través de cada capa. Esta biblioteca hace esa traslación con matrices de transferencia y puede
sustituir ese cálculo. En G2, las superficies sin parámetros JCA siguen con admitancia real estimada desde la
absorción (informe 40). Aquí cada una tiene una impedancia compleja pasiva coherente con su absorción.

## Datos de terceros

La absorción publicada que se usa para ajustar y contrastar sale de manuales y tablas de referencia
(Everest y Pohlmann, Sengpiel, akustik.ua y SFU). No está en el repositorio: `datos/LEEME.md` explica el
formato. El repositorio guarda los parámetros ajustados (`resultados/parametros_ajustados.json`) y los errores
del contraste, que son resultados propios. Por eso la biblioteca se regenera igual con ese archivo o sin él,
y las dos regeneraciones se han comprobado idénticas. Los parámetros físicos de entrada (resistividades de
fabricante y conjuntos JCA publicados) van citados en `materiales/catalogo.py`.

## Reproducir

```
python generar_todo.py        # ajustes (si hay datos/alfa_publicada.json), tablas, JSON, JS, documentación y figura
node js/prueba_materiales.mjs # el módulo JS frente a la referencia y comprobación de pasividad
```

## Dispersión

Desde la versión 1.1.0, cada material trae una profundidad característica h y su coeficiente de dispersión
s(f) = mín(0,99; máx(0,05; 0,5·√(h·f/343))). Es la regla que siguen todas las superficies de BRAS (ensayo 39). La h
sale del material análogo de BRAS o es un valor asignado y marcado como tal.

## Siguiente paso

Medidas de fase para las construcciones de diseño (microperforados, perforados, membranas) y una medida con cámara
de aire que separe reacción local y extendida.
