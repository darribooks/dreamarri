# Ensayo 39 · Fase medida, incidencia oblicua y dispersión de la biblioteca de materiales

**Pregunta.** ¿Cuánto se equivoca la fase de cada clase de modelo de la biblioteca (ensayo 38) frente a
medidas independientes? ¿Acierta la absorción con el ángulo? ¿Con qué regla se añade la dispersión?

**Respuesta corta.**

- **Fase:** frente al factor de reflexión complejo medido en tubo, el error va de unos 5° con JCA de la
  misma familia de material a 77° sin modelo de fase.
- **Melamina:** la caracterización que usaba la biblioteca daba 24° frente a esas probetas. La biblioteca
  pasa a usar la media medida.
- **Ángulo:** la absorción a 30°, 45° y 60° predicha solo desde la medida de 0° acierta mejor que repetir la
  de 0°.
- **Dispersión:** BRAS sigue una regla exacta por profundidad característica, y la biblioteca ya la incluye.

![Ensayo 39](resultados/ensayo39.png)

Figura: (a) Error angular medio del factor de reflexión en tubo (200 Hz – 4 kHz) para cada clase de modelo, en
tres probetas de melamina y dos de lana de vidrio. La barra es la media. (b) Placa RockFon Sonar G de 20 mm. Los
puntos son la medida de BRAS: a 0° en tubo y a 30°, 45° y 60° in situ. Las líneas son el modelo, con la resistividad
ajustada solo a 0° y los ángulos oblicuos predichos con reacción extendida. (c) Dispersión de BRAS frente a la regla
por profundidad característica en sus 33 superficies.

## 1. Fase frente a tubo de impedancia

Se usan el coeficiente de reflexión complejo y los parámetros JCA caracterizados de Gaborit et al.: tres probetas de
melamina y dos de lana de vidrio, con fondo rígido, de 200 a 4000 Hz cada 4 Hz, sin el tramo 580–620 Hz.

| Clase de modelo (lo que se sabe del material) | Error de fase medio | Peor probeta | Error de nivel |
|---|---:|---:|---:|
| JCA con los parámetros de la propia probeta | 5,06° | 8,85° | 0,53 dB |
| JCA con la media de las otras probetas de su familia | 5,35° | 7,28° | 0,48 dB |
| Miki con la resistividad σ | 7,78° | 10,81° | 0,74 dB |
| JCA simple con σ (la capa pasiva de la biblioteca) | 12,15° | 17,59° | 0,94 dB |
| JCA simple ajustado solo a la absorción por tercios | 12,71° | 19,41° | 0,50 dB |
| JCA de otra caracterización de melamina (la que usaba la biblioteca) | 24,12° | 25,05° | 2,64 dB |
| Admitancia real deducida de α, sin modelo de fase (lo que hace G2 hoy sin parámetros) | 77,49° | 110,1° | 0 dB |

- **Contraste con Codex:** las dos primeras filas coinciden con lo que obtuvo por su cuenta (5,04° y 5,33°).
- **Melamina:** dos caracterizaciones publicadas difieren tanto que la fase cambia 24°. Un JCA de literatura no es
  «confianza alta» si nadie lo ha contrastado con R medido. La biblioteca usa ahora la media de las probetas de
  Gaborit para la melamina y añade su lana de vidrio densa. La caracterización anterior queda como variante
  (`melamina_50_jca_kino`).
- **Lo que vale la absorción sola:** ajustar el material solo a la absorción deja unos 13° de fase. Es mucho mejor
  que los 77° de la admitancia real, pero no llega a los 5° de un JCA contrastado.
- **JCA simple:** se probó a cambiar sus relaciones por defecto entre σ y las longitudes características, con
  validación cruzada entre familias. Lo elegido con melamina empeora la lana (8,25° frente a 5,60°), y lo elegido
  con lana mejora la melamina (12,03° frente a 16,52°). Como no mejora en las dos direcciones, no se cambia.

### Comprobación con el archivo original de Zenodo (V5)

V1 leía la conversión de estos datos que hay en la carpeta privada de G2. V5 lee directamente el `dataset.zip`
original. Su md5 (`a2706f38b7145dcd5b8ed168b935e1fc`) es el que publica Zenodo.

- **Conversión de G2:** el R complejo coincide con el original hasta 7·10⁻⁹ (redondeo a 8 decimales). No está
  conjugado, y los parámetros y espesores son los mismos.
- **V1 repetido solo con el original:** sale idéntico en los 196 números de `v1_fase_tubo.json`. La tabla de arriba
  no depende de la conversión de G2.
- **Condiciones de medida:** los registros de las cinco medidas confirman el aire supuesto (23 °C y 100,9 kPa). El
  generador corta por debajo de 200 Hz, que es donde empieza V1.
- **Tramo 580–620 Hz:** el README del conjunto de datos no lo menciona. En los datos, la medida es entre 1,5 y 2 veces
  más rugosa ahí que entre 500 y 700 Hz. Incluirlo cambia poco: 5,02° frente a 5,06° con el JCA propio, y 76,94°
  frente a 77,49° sin modelo de fase.
- **Banda hasta 4520 Hz** (el final del archivo): 5,75° con el JCA propio, 11,74° con JCA simple y 76,86° sin modelo
  de fase. El orden de las clases no cambia.
- **Medias de los autores:** el archivo de medias de la melamina difiere un 0,3 % en σ y en α∞ de la media de las
  tres probetas, que es la que usa la biblioteca. La diferencia es pequeña frente a la dispersión entre probetas.

## 2. Incidencia oblicua

En la placa RockFon Sonar G de BRAS se ajusta σ solo a la medida de tubo a 0° (error 0,045) y se predicen 30°, 45° y
60°, entre 400 Hz y 10 kHz:

| Predicción | Error medio de α |
|---|---:|
| Reacción extendida (por defecto en la biblioteca) | 0,088 |
| Reacción local | 0,089 |
| Repetir α(0°) en todos los ángulos | 0,151 |

- **Ángulo:** la medida sube 0,20 de media entre 0° y 60°. El modelo recoge la mayor parte de esa subida, aunque
  queda unos 0,04–0,06 por debajo.
- **Reacción local o extendida:** en una placa fina y densa (σ ≈ 130 kPa·s/m²) dan casi lo mismo. Donde se separan
  es en capas gruesas de σ baja y con cámara de aire, y para eso hace falta otra medida.

## 3. Dispersión

En las 33 superficies de BRAS con profundidad característica h, la dispersión sigue

s(f) = mín(0,99; máx(0,05; 0,5·√(h·f/343)))

con un error máximo de 0,0035, que es el redondeo de sus tablas. El ajuste libre devuelve a = 0,5, exponente 0,500 y
tope 0,99. La biblioteca asigna a cada material la h del material análogo de BRAS, o un valor asignado y marcado
cuando no hay análogo, y da s por tercios y por octavas. En JS: `MA.dispersion(id, f)`.

## Cambios en la biblioteca (v1.1.0)

- **Melamina:** JCA medio de Gaborit et al., con confianza alta contrastada en tubo. La caracterización anterior
  queda como variante de confianza media.
- **Material nuevo:** lana de vidrio densa de 49 mm (JCA medido).
- **JCA de literatura sin contraste de fase:** pasa a confianza media (lana de vidrio de 32 kg/m³ y lana de roca de
  160 kg/m³).
- **Clase de fase:** cada material lleva su clase con el error medido aquí (`MA.incertidumbreFase(id)`).
- **Dispersión:** profundidad característica y s(f) en cada material.
- **Resultado:** 57 materiales, todos pasivos. Confianza alta en 6 (4 contrastados en tubo y 2 de referencia),
  media en 30 y baja en 21.

## Lo que sigue abierto

- **Fase en construcciones de diseño:** microperforados, placas perforadas y membranas no tienen medida de fase propia.
- **Superficies duras ajustadas:** en ellas el error de fase pesa poco, porque |R| ≈ 1.
- **Reacción local o extendida:** distinguirlas necesita una medida con cámara de aire.
- **BRAS:** sus archivos de superficie solo traen módulo. Su ficha dice que la impedancia sin procesar se pide a los
  autores.

## Reproducir

```
python experimentos/v1_fase_tubo.py
python experimentos/v2_rockfon_angulo.py
python experimentos/v3_jca_simple.py
python experimentos/v4_dispersion_bras.py
python experimentos/figura.py
GABORIT_ZIP=/ruta/gaborit-3967083.zip python experimentos/v5_original_zenodo.py
```

Los datos de terceros no están en el repositorio: `datos/LEEME.md` dice cuáles son y dónde ponerlos. Todo el código es
propio y no se ha ejecutado código de Codex.
