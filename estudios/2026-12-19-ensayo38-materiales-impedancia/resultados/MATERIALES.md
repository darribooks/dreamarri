# Biblioteca de materiales acústicos de Dreamarri · v1.1.0

Impedancia compleja de superficie, reflexión y absorción de cada material, de 20 Hz a 20 kHz por tercios de octava. Generado por `materiales/documentar.py` a partir de `materiales_acusticos.json`.

## Convenciones

- Tiempo: e^{+jωt}; ζ = Zs/(ρ0·c0), incidencia normal; R = (ζ·cosθ − 1)/(ζ·cosθ + 1) con reacción local. Para e^{−iωt}, conjugar.
- Aire: 20 °C, 101,325 kPa → ρ0 = 1,2041 kg/m³, c0 = 343,21 m/s, ρ0·c0 = 413,26 Pa·s/m.
- ζ = Zs/(ρ0·c0) en incidencia normal; Zs en Pa·s/m = ζ·ρ0·c0. Re ζ ≥ 0 en todos los materiales (pasivos).
- R0 = (ζ − 1)/(ζ + 1). α0 = 1 − |R0|². α est = absorción estadística (fórmula de Paris, 48 ángulos), con reacción extendida en las capas porosas y de aire no particionadas.
- Bandas: tercios de octava ISO 266 (base 10), 20 Hz – 20 kHz; ζ, R0, α0 y α_est en la frecuencia central; *_banda = media de 7 puntos en el tercio.

## Incertidumbre de la fase por clase de modelo

Error angular medio del factor de reflexión frente a medidas en tubo (200 Hz – 4 kHz, cinco probetas de melamina y lana de vidrio; ensayo 39):

| Clase | Qué es | Error de fase medido |
|---|---|---:|
| `referencia` | superficie ideal | 0,0° |
| `jca_validado` | JCA con parámetros de la misma familia contrastados en tubo | 5,3° |
| `sigma_miki` | Miki con la resistividad del material | 7,8° |
| `ajustado` | capa porosa ajustada solo a la absorción | 12,7° |
| `jca_literatura` | JCA de otra caracterización publicada, sin contraste de fase propio (peor caso medido: melamina de Kino y Ueno frente a las probetas de Gaborit) | 24,1° |
| `diseno` | construcción resonante de diseño (Maa, masa y cámara): sin medida de fase propia | sin medida |
| — | admitancia real deducida de α (sin modelo de fase) | 77,5° |

En superficies duras (|R| ≈ 1) un error de fase pesa poco en la presión reflejada; donde más importa es en absorbentes y resonadores.

## Dispersión

s = mín(0,99; máx(0,05; 0,5·√(h·f/343))) con h = profundidad característica (regla de BRAS, ensayo 39). Cada material indica su h y de qué superficie de BRAS sale o si es un valor asignado.

## Confianza

- **alta**: modelo físico con parámetros medidos publicados (JCA).
- **media**: modelo físico con parámetros de fabricante o de diseño, o con 1–2 parámetros ajustados con sentido físico.
- **baja**: parámetros efectivos ajustados a la α de sala reverberante. El módulo queda contrastado en 125 Hz – 4 kHz; la fase es la del modelo elegido y fuera de ese intervalo es extrapolación.

## Límites

- La α publicada viene de sala reverberante (muestras finitas, efecto de borde). Para porosos el modelo de capa infinita da del orden de 0,1–0,2 menos en 250–1000 Hz. Es una diferencia conocida, no un error de la tabla.
- Ventanas, tabiques y paneles: lo que se transmite cuenta como absorbido, como en la medida.
- Butacas y público: superficies equivalentes para representar una zona, no paredes reales.
- La dispersión sigue la regla de BRAS por profundidad característica: es una estimación, no una medida del material.
- No incluye la transmisión entre salas como dato aparte.

## Índice

| id | Material | Grupo | Uso | Confianza | α est 125 | 250 | 500 | 1k | 2k | 4k |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| `rigido_ideal` | Superficie rígida ideal | Referencia | control | alta | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| `absorbente_ideal` | Absorbente ideal adaptado (ζ = 1) | Referencia | control | alta | 0,91 | 0,91 | 0,91 | 0,91 | 0,91 | 0,91 |
| `lana_roca_40_50` | Lana de roca 40 kg/m³, 50 mm, sobre pared | Acondicionamiento acústico | tratamiento | media | 0,14 | 0,33 | 0,59 | 0,82 | 0,93 | 0,95 |
| `lana_roca_40_100` | Lana de roca 40 kg/m³, 100 mm, sobre pared | Acondicionamiento acústico | tratamiento | media | 0,38 | 0,68 | 0,89 | 0,94 | 0,95 | 0,96 |
| `lana_roca_60_50` | Lana de roca 60 kg/m³, 50 mm, sobre pared | Acondicionamiento acústico | tratamiento | media | 0,15 | 0,35 | 0,63 | 0,86 | 0,94 | 0,95 |
| `lana_roca_40_50_camara100` | Lana de roca 40 kg/m³, 50 mm, separada 100 mm de la pared | Acondicionamiento acústico | tratamiento | media | 0,28 | 0,60 | 0,84 | 0,87 | 0,92 | 0,95 |
| `lana_roca_32_100_camara200` | Lana de roca 32 kg/m³, 100 mm, con 200 mm de cámara (techo o nube) | Acondicionamiento acústico | techo | media | 0,67 | 0,87 | 0,88 | 0,93 | 0,95 | 0,96 |
| `trampa_graves_roca_200_camara100` | Trampa de graves porosa: lana de roca 40 kg/m³, 200 mm + 100 mm de aire | Acondicionamiento acústico | tratamiento | media | 0,77 | 0,87 | 0,91 | 0,94 | 0,95 | 0,96 |
| `lana_vidrio_16_75` | Lana de vidrio 16 kg/m³, 75 mm | Acondicionamiento acústico | tratamiento | media | 0,24 | 0,48 | 0,74 | 0,90 | 0,94 | 0,96 |
| `lana_vidrio_16_100` | Lana de vidrio 16 kg/m³, 100 mm | Acondicionamiento acústico | tratamiento | media | 0,35 | 0,63 | 0,86 | 0,94 | 0,95 | 0,96 |
| `lana_vidrio_32_25_jca` | Lana de vidrio 32 kg/m³, 25 mm (JCA) | Acondicionamiento acústico | tratamiento | media | 0,07 | 0,18 | 0,36 | 0,57 | 0,76 | 0,87 |
| `lana_vidrio_32_50_jca` | Lana de vidrio 32 kg/m³, 50 mm (JCA) | Acondicionamiento acústico | tratamiento | media | 0,18 | 0,40 | 0,65 | 0,84 | 0,93 | 0,95 |
| `lana_vidrio_48_50` | Panel de lana de vidrio 48 kg/m³, 50 mm (tipo Owens Corning 703) | Acondicionamiento acústico | tratamiento | media | 0,15 | 0,36 | 0,66 | 0,88 | 0,94 | 0,95 |
| `lana_roca_160_40_jca` | Panel rígido de lana de roca 160 kg/m³, 39 mm (JCA) | Acondicionamiento acústico | tratamiento | media | 0,23 | 0,41 | 0,61 | 0,74 | 0,81 | 0,88 |
| `melamina_25_jca` | Espuma de melamina 25 mm (JCA) | Acondicionamiento acústico | tratamiento | alta | 0,05 | 0,15 | 0,35 | 0,58 | 0,75 | 0,85 |
| `melamina_50_jca` | Espuma de melamina 50 mm (JCA) | Acondicionamiento acústico | tratamiento | alta | 0,13 | 0,34 | 0,62 | 0,83 | 0,92 | 0,95 |
| `melamina_100_jca` | Espuma de melamina 100 mm (JCA) | Acondicionamiento acústico | tratamiento | alta | 0,41 | 0,70 | 0,88 | 0,94 | 0,95 | 0,96 |
| `melamina_50_jca_kino` | Espuma de melamina 50 mm (JCA, caracterización de Kino y Ueno) | Acondicionamiento acústico | tratamiento | media | 0,18 | 0,34 | 0,55 | 0,77 | 0,90 | 0,93 |
| `lana_vidrio_densa_49_jca` | Lana de vidrio densa (≈ 76 kPa·s/m²), 49 mm (JCA medida) | Acondicionamiento acústico | tratamiento | alta | 0,31 | 0,55 | 0,71 | 0,79 | 0,87 | 0,93 |
| `espuma_pu_25` | Espuma de poliuretano 25 mm (1") | Acondicionamiento acústico | tratamiento | baja | 0,08 | 0,24 | 0,51 | 0,74 | 0,85 | 0,90 |
| `espuma_pu_13` | Espuma de poliuretano 13 mm (1/2") | Acondicionamiento acústico | tratamiento | baja | 0,02 | 0,08 | 0,24 | 0,50 | 0,74 | 0,85 |
| `techo_fibra_mineral_plenum` | Techo registrable de fibra mineral 15 mm con plénum de 400 mm | Acondicionamiento acústico | techo | media | 0,65 | 0,80 | 0,68 | 0,73 | 0,81 | 0,89 |
| `placa_acustica_19_pegada` | Placa acústica de fibra 19 mm (3/4") pegada al soporte | Acondicionamiento acústico | techo | baja | 0,09 | 0,24 | 0,45 | 0,62 | 0,72 | 0,80 |
| `microperforado_05_1pc_c50` | Microperforado: orificios 0,5 mm, 1 %, chapa 0,5 mm, cámara 50 mm | Acondicionamiento acústico | tratamiento | media | 0,03 | 0,12 | 0,44 | 0,51 | 0,19 | 0,12 |
| `microperforado_05_1pc_c100` | Microperforado: orificios 0,5 mm, 1 %, chapa 0,5 mm, cámara 100 mm | Acondicionamiento acústico | tratamiento | media | 0,11 | 0,34 | 0,58 | 0,32 | 0,21 | 0,17 |
| `yeso_perforado_8_15pc` | Placa de yeso perforada 12,5 mm (Ø 8 mm, 15 %) + 50 mm lana + plénum 200 mm | Acondicionamiento acústico | techo | media | 0,41 | 0,78 | 0,80 | 0,70 | 0,39 | 0,15 |
| `madera_perforada_16_6pc` | Tablero perforado 16 mm (Ø 8 mm, 6 %) + 50 mm lana + 50 mm aire | Acondicionamiento acústico | tratamiento | media | 0,39 | 0,80 | 0,45 | 0,20 | 0,08 | 0,02 |
| `resonador_membrana_4mm_c100` | Resonador de membrana: contrachapado 4 mm, cámara 100 mm con 50 mm de lana | Acondicionamiento acústico | tratamiento | media | 0,38 | 0,05 | 0,01 | 0,00 | 0,00 | 0,00 |
| `contrachapado_3mm_c75_lana` | Contrachapado 3–4 mm sobre cámara de 75 mm con lana mineral | Acondicionamiento acústico | tratamiento | media | 0,68 | 0,20 | 0,06 | 0,05 | 0,06 | 0,07 |
| `cortina_pesada_plisada` | Cortina pesada de terciopelo (610 g/m², plisada al 50 %) a 100 mm de la pared | Construcción y acabados | pared | media | 0,10 | 0,32 | 0,62 | 0,82 | 0,62 | 0,63 |
| `cortina_media_plisada` | Cortina media de terciopelo (475 g/m², plisada al 50 %) a 100 mm de la pared | Construcción y acabados | pared | media | 0,08 | 0,28 | 0,58 | 0,80 | 0,58 | 0,59 |
| `cortina_ligera_lisa` | Cortina ligera de muletón (340 g/m²) lisa | Construcción y acabados | pared | baja | 0,00 | 0,01 | 0,03 | 0,11 | 0,29 | 0,35 |
| `moqueta_gruesa_hormigon` | Moqueta gruesa pegada sobre hormigón | Construcción y acabados | suelo | media | 0,01 | 0,05 | 0,14 | 0,30 | 0,49 | 0,66 |
| `moqueta_sobre_fieltro` | Moqueta gruesa sobre fieltro | Construcción y acabados | suelo | baja | 0,11 | 0,28 | 0,49 | 0,64 | 0,73 | 0,82 |
| `moqueta_fina` | Moqueta fina de exterior/interior | Construcción y acabados | suelo | media | 0,01 | 0,02 | 0,07 | 0,22 | 0,46 | 0,66 |
| `hormigon_liso` | Hormigón liso / terrazo | Construcción y acabados | pared, suelo, techo | baja | 0,00 | 0,00 | 0,01 | 0,01 | 0,02 | 0,03 |
| `hormigon_rugoso` | Hormigón rugoso sin pintar | Construcción y acabados | pared, techo | baja | 0,01 | 0,02 | 0,03 | 0,03 | 0,05 | 0,07 |
| `bloque_hormigon_visto` | Bloque de hormigón visto (poroso, sin pintar) | Construcción y acabados | pared | baja | 0,14 | 0,18 | 0,24 | 0,31 | 0,40 | 0,50 |
| `bloque_hormigon_pintado` | Bloque de hormigón pintado | Construcción y acabados | pared | baja | 0,02 | 0,03 | 0,04 | 0,06 | 0,08 | 0,12 |
| `ladrillo_visto` | Ladrillo visto sin vidriar | Construcción y acabados | pared | baja | 0,01 | 0,02 | 0,03 | 0,04 | 0,05 | 0,07 |
| `ladrillo_pintado` | Ladrillo pintado | Construcción y acabados | pared | baja | 0,00 | 0,00 | 0,01 | 0,02 | 0,02 | 0,03 |
| `enlucido_yeso_liso` | Enlucido de yeso liso sobre fábrica | Construcción y acabados | pared, techo | baja | 0,00 | 0,01 | 0,02 | 0,03 | 0,04 | 0,05 |
| `enlucido_rugoso` | Enlucido rugoso sobre rastrel | Construcción y acabados | pared, techo | baja | 0,01 | 0,01 | 0,02 | 0,03 | 0,04 | 0,05 |
| `marmol_baldosa` | Mármol o baldosa cerámica vidriada | Construcción y acabados | suelo, pared | baja | 0,00 | 0,00 | 0,00 | 0,01 | 0,02 | 0,03 |
| `linoleo_vinilo` | Linóleo, vinilo o corcho pegado sobre hormigón | Construcción y acabados | suelo | baja | 0,00 | 0,01 | 0,02 | 0,02 | 0,03 | 0,04 |
| `parquet_pegado` | Parqué pegado sobre hormigón | Construcción y acabados | suelo | baja | 0,01 | 0,03 | 0,04 | 0,05 | 0,07 | 0,09 |
| `agua_hielo` | Lámina de agua o hielo | Construcción y acabados | suelo | baja | 0,00 | 0,00 | 0,01 | 0,01 | 0,02 | 0,03 |
| `placa_yeso_tabique` | Tabique de placa de yeso 12,5 mm a dos caras sobre montantes (cámara 89 mm vacía) | Construcción y acabados | pared, techo | media | 0,28 | 0,09 | 0,05 | 0,05 | 0,07 | 0,09 |
| `contrachapado_rastreles` | Contrachapado 9,5 mm (3/8") sobre rastreles (cámara 50 mm) | Construcción y acabados | pared | media | 0,28 | 0,21 | 0,12 | 0,09 | 0,10 | 0,13 |
| `suelo_madera_rastreles` | Tarima de madera sobre rastreles (cámara 200 mm) | Construcción y acabados | suelo, escenario | media | 0,15 | 0,11 | 0,07 | 0,06 | 0,06 | 0,09 |
| `vidrio_ventana_4mm` | Ventana de vidrio simple 4 mm | Construcción y acabados | ventana | media | 0,31 | 0,17 | 0,07 | 0,07 | 0,09 | 0,12 |
| `vidrio_grueso_6mm` | Luna de vidrio 6 mm de gran tamaño | Construcción y acabados | ventana | media | 0,18 | 0,06 | 0,02 | 0,02 | 0,02 | 0,03 |
| `doble_acristalamiento` | Doble acristalamiento 3 + 10 + 3 mm | Construcción y acabados | ventana | media | 0,13 | 0,03 | 0,05 | 0,01 | 0,01 | 0,02 |
| `butacas_tapizadas_ocupadas` | Butacas tapizadas ocupadas (superficie equivalente) | Mobiliario y público | patio de butacas | baja | 0,60 | 0,78 | 0,86 | 0,90 | 0,93 | 0,95 |
| `butacas_tapizadas_vacias` | Butacas tapizadas vacías (superficie equivalente) | Mobiliario y público | patio de butacas | baja | 0,49 | 0,65 | 0,76 | 0,85 | 0,91 | 0,94 |
| `butacas_madera_vacias` | Asientos de madera o metal vacíos (superficie equivalente) | Mobiliario y público | patio de butacas | baja | 0,14 | 0,19 | 0,24 | 0,30 | 0,35 | 0,38 |
| `bancos_madera_ocupados` | Bancos de madera ocupados (superficie equivalente) | Mobiliario y público | patio de butacas | baja | 0,52 | 0,65 | 0,76 | 0,85 | 0,91 | 0,94 |

## Acondicionamiento acústico

### `lana_roca_40_50` · Lana de roca 40 kg/m³, 50 mm, sobre pared

Uso: tratamiento. Confianza: **media**.

Clase de fase: `sigma_miki` (≈ 7,8° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (Miki): 50,0 mm, σ = 10300 Pa·s/m²

Fondo: pared rígida.

Fuentes: Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,944 | -40,5 | 0,9989 | -2,8 | 0,002 | 0,006 | 0,05 |
| 25 | 0,967 | -32,2 | 0,9981 | -3,6 | 0,004 | 0,009 | 0,05 |
| 31,5 | 0,968 | -25,6 | 0,9971 | -4,5 | 0,006 | 0,014 | 0,05 |
| 40 | 0,952 | -20,4 | 0,9954 | -5,6 | 0,009 | 0,022 | 0,05 |
| 50 | 0,926 | -16,2 | 0,9930 | -7,0 | 0,014 | 0,033 | 0,05 |
| 63 | 0,891 | -12,9 | 0,9895 | -8,8 | 0,021 | 0,049 | 0,05 |
| 80 | 0,852 | -10,3 | 0,9843 | -11,0 | 0,031 | 0,071 | 0,05 |
| 100 | 0,811 | -8,22 | 0,9768 | -13,7 | 0,046 | 0,101 | 0,05 |
| 125 | 0,770 | -6,55 | 0,9660 | -17,1 | 0,067 | 0,141 | 0,05 |
| 160 | 0,731 | -5,22 | 0,9504 | -21,3 | 0,097 | 0,192 | 0,05 |
| 200 | 0,694 | -4,15 | 0,9282 | -26,4 | 0,138 | 0,254 | 0,05 |
| 250 | 0,662 | -3,28 | 0,8969 | -32,7 | 0,196 | 0,328 | 0,05 |
| 315 | 0,636 | -2,58 | 0,8531 | -40,4 | 0,272 | 0,411 | 0,05 |
| 400 | 0,616 | -2,01 | 0,7930 | -49,7 | 0,371 | 0,501 | 0,05 |
| 500 | 0,606 | -1,53 | 0,7125 | -60,8 | 0,492 | 0,593 | 0,05 |
| 630 | 0,608 | -1,13 | 0,6086 | -74,0 | 0,630 | 0,683 | 0,05 |
| 800 | 0,627 | -0,785 | 0,4814 | -89,6 | 0,768 | 0,763 | 0,05 |
| 1000 | 0,670 | -0,480 | 0,3352 | -108,4 | 0,888 | 0,831 | 0,05 |
| 1250 | 0,756 | -0,203 | 0,1795 | -133,5 | 0,968 | 0,881 | 0,05 |
| 1600 | 0,923 | 0,0420 | 0,0458 | 150,3 | 0,998 | 0,914 | 0,05 |
| 2000 | 1,24 | 0,183 | 0,1343 | 32,7 | 0,982 | 0,931 | 0,05 |
| 2500 | 1,62 | -0,0898 | 0,2402 | -6,2 | 0,942 | 0,938 | 0,05 |
| 3150 | 1,31 | -0,567 | 0,2717 | -47,6 | 0,926 | 0,943 | 0,05 |
| 4000 | 0,898 | -0,310 | 0,1694 | -98,9 | 0,971 | 0,954 | 0,05 |
| 5000 | 1,07 | 0,0472 | 0,0392 | 34,4 | 0,998 | 0,961 | 0,06 |
| 6300 | 1,22 | -0,294 | 0,1638 | -45,8 | 0,973 | 0,959 | 0,07 |
| 8000 | 0,986 | -0,0320 | 0,0177 | -113,2 | 1,000 | 0,963 | 0,08 |
| 10000 | 1,06 | -0,218 | 0,1095 | -67,7 | 0,988 | 0,966 | 0,09 |
| 12500 | 1,14 | -0,113 | 0,0856 | -35,1 | 0,993 | 0,969 | 0,10 |
| 16000 | 1,12 | -0,0877 | 0,0683 | -34,9 | 0,995 | 0,971 | 0,11 |
| 20000 | 1,05 | -0,114 | 0,0599 | -64,6 | 0,996 | 0,973 | 0,12 |

</details>

### `lana_roca_40_100` · Lana de roca 40 kg/m³, 100 mm, sobre pared

Uso: tratamiento. Confianza: **media**.

Clase de fase: `sigma_miki` (≈ 7,8° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (Miki): 100,0 mm, σ = 10300 Pa·s/m²

Fondo: pared rígida.

Fuentes: Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,10 | -20,4 | 0,9947 | -5,6 | 0,011 | 0,022 | 0,05 |
| 25 | 1,10 | -16,2 | 0,9917 | -7,0 | 0,016 | 0,033 | 0,05 |
| 31,5 | 1,08 | -12,9 | 0,9872 | -8,8 | 0,025 | 0,050 | 0,05 |
| 40 | 1,06 | -10,3 | 0,9804 | -11,0 | 0,039 | 0,075 | 0,05 |
| 50 | 1,04 | -8,16 | 0,9702 | -13,8 | 0,059 | 0,108 | 0,05 |
| 63 | 1,01 | -6,49 | 0,9550 | -17,1 | 0,088 | 0,154 | 0,05 |
| 80 | 0,991 | -5,15 | 0,9328 | -21,2 | 0,130 | 0,214 | 0,05 |
| 100 | 0,971 | -4,08 | 0,9006 | -26,2 | 0,189 | 0,289 | 0,05 |
| 125 | 0,955 | -3,22 | 0,8552 | -32,0 | 0,269 | 0,378 | 0,05 |
| 160 | 0,944 | -2,53 | 0,7930 | -38,8 | 0,371 | 0,479 | 0,05 |
| 200 | 0,942 | -1,96 | 0,7113 | -46,4 | 0,494 | 0,584 | 0,05 |
| 250 | 0,950 | -1,50 | 0,6100 | -54,4 | 0,628 | 0,686 | 0,05 |
| 315 | 0,972 | -1,12 | 0,4928 | -61,9 | 0,757 | 0,775 | 0,05 |
| 400 | 1,02 | -0,799 | 0,3685 | -67,3 | 0,864 | 0,847 | 0,05 |
| 500 | 1,09 | -0,539 | 0,2531 | -66,2 | 0,936 | 0,897 | 0,05 |
| 630 | 1,20 | -0,343 | 0,1788 | -50,6 | 0,968 | 0,928 | 0,05 |
| 800 | 1,36 | -0,248 | 0,1842 | -28,5 | 0,966 | 0,942 | 0,05 |
| 1000 | 1,50 | -0,317 | 0,2345 | -25,2 | 0,945 | 0,944 | 0,05 |
| 1250 | 1,43 | -0,493 | 0,2643 | -37,3 | 0,930 | 0,943 | 0,05 |
| 1600 | 1,19 | -0,477 | 0,2292 | -56,0 | 0,947 | 0,944 | 0,05 |
| 2000 | 1,11 | -0,272 | 0,1377 | -61,0 | 0,981 | 0,950 | 0,05 |
| 2500 | 1,22 | -0,210 | 0,1371 | -38,0 | 0,981 | 0,953 | 0,05 |
| 3150 | 1,13 | -0,274 | 0,1417 | -56,6 | 0,980 | 0,955 | 0,05 |
| 4000 | 1,14 | -0,162 | 0,0994 | -45,2 | 0,990 | 0,958 | 0,05 |
| 5000 | 1,09 | -0,177 | 0,0944 | -58,4 | 0,991 | 0,960 | 0,06 |
| 6300 | 1,10 | -0,161 | 0,0891 | -54,7 | 0,992 | 0,962 | 0,07 |
| 8000 | 1,08 | -0,135 | 0,0761 | -54,7 | 0,994 | 0,965 | 0,08 |
| 10000 | 1,07 | -0,109 | 0,0617 | -55,9 | 0,996 | 0,967 | 0,09 |
| 12500 | 1,06 | -0,0954 | 0,0557 | -53,2 | 0,997 | 0,969 | 0,10 |
| 16000 | 1,06 | -0,0817 | 0,0479 | -53,8 | 0,998 | 0,971 | 0,11 |
| 20000 | 1,05 | -0,0706 | 0,0410 | -55,4 | 0,998 | 0,974 | 0,12 |

</details>

### `lana_roca_60_50` · Lana de roca 60 kg/m³, 50 mm, sobre pared

Uso: tratamiento. Confianza: **media**.

Clase de fase: `sigma_miki` (≈ 7,8° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (Miki): 50,0 mm, σ = 14300 Pa·s/m²

Fondo: pared rígida.

Fuentes: Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,912 | -40,5 | 0,9989 | -2,8 | 0,002 | 0,005 | 0,05 |
| 25 | 0,952 | -32,2 | 0,9982 | -3,6 | 0,004 | 0,008 | 0,05 |
| 31,5 | 0,968 | -25,6 | 0,9971 | -4,5 | 0,006 | 0,013 | 0,05 |
| 40 | 0,968 | -20,4 | 0,9954 | -5,6 | 0,009 | 0,021 | 0,05 |
| 50 | 0,955 | -16,2 | 0,9928 | -7,0 | 0,014 | 0,032 | 0,05 |
| 63 | 0,934 | -12,9 | 0,9889 | -8,8 | 0,022 | 0,047 | 0,05 |
| 80 | 0,908 | -10,3 | 0,9832 | -11,0 | 0,033 | 0,070 | 0,05 |
| 100 | 0,879 | -8,17 | 0,9747 | -13,8 | 0,050 | 0,100 | 0,05 |
| 125 | 0,849 | -6,51 | 0,9622 | -17,2 | 0,074 | 0,142 | 0,05 |
| 160 | 0,820 | -5,17 | 0,9439 | -21,4 | 0,109 | 0,196 | 0,05 |
| 200 | 0,793 | -4,10 | 0,9175 | -26,5 | 0,158 | 0,263 | 0,05 |
| 250 | 0,770 | -3,24 | 0,8799 | -32,7 | 0,226 | 0,344 | 0,05 |
| 315 | 0,752 | -2,54 | 0,8274 | -40,1 | 0,315 | 0,436 | 0,05 |
| 400 | 0,742 | -1,97 | 0,7561 | -48,9 | 0,428 | 0,535 | 0,05 |
| 500 | 0,741 | -1,50 | 0,6631 | -59,0 | 0,560 | 0,634 | 0,05 |
| 630 | 0,753 | -1,11 | 0,5477 | -70,2 | 0,700 | 0,727 | 0,05 |
| 800 | 0,784 | -0,774 | 0,4132 | -82,1 | 0,829 | 0,807 | 0,05 |
| 1000 | 0,844 | -0,485 | 0,2673 | -93,1 | 0,929 | 0,868 | 0,05 |
| 1250 | 0,949 | -0,238 | 0,1239 | -95,1 | 0,985 | 0,910 | 0,05 |
| 1600 | 1,13 | -0,0551 | 0,0667 | -21,3 | 0,996 | 0,934 | 0,05 |
| 2000 | 1,40 | -0,0350 | 0,1675 | -4,2 | 0,972 | 0,944 | 0,05 |
| 2500 | 1,54 | -0,326 | 0,2456 | -23,9 | 0,940 | 0,945 | 0,05 |
| 3150 | 1,22 | -0,515 | 0,2455 | -54,2 | 0,940 | 0,947 | 0,05 |
| 4000 | 0,990 | -0,266 | 0,1326 | -84,5 | 0,982 | 0,954 | 0,05 |
| 5000 | 1,17 | -0,0706 | 0,0829 | -21,3 | 0,993 | 0,958 | 0,06 |
| 6300 | 1,15 | -0,283 | 0,1474 | -54,7 | 0,978 | 0,957 | 0,07 |
| 8000 | 1,08 | -0,0827 | 0,0538 | -45,4 | 0,997 | 0,961 | 0,08 |
| 10000 | 1,06 | -0,183 | 0,0930 | -66,8 | 0,991 | 0,964 | 0,09 |
| 12500 | 1,11 | -0,144 | 0,0845 | -49,8 | 0,993 | 0,966 | 0,10 |
| 16000 | 1,09 | -0,117 | 0,0700 | -50,1 | 0,995 | 0,968 | 0,11 |
| 20000 | 1,05 | -0,102 | 0,0546 | -62,5 | 0,997 | 0,970 | 0,12 |

</details>

### `lana_roca_40_50_camara100` · Lana de roca 40 kg/m³, 50 mm, separada 100 mm de la pared

Uso: tratamiento. Confianza: **media**.

Clase de fase: `sigma_miki` (≈ 7,8° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (Miki): 50,0 mm, σ = 10300 Pa·s/m²
2. Cámara de aire 100 mm

Fondo: pared rígida.

Fuentes: Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,908 | -16,5 | 0,9934 | -6,9 | 0,013 | 0,011 | 0,05 |
| 25 | 0,891 | -13,1 | 0,9898 | -8,7 | 0,020 | 0,018 | 0,05 |
| 31,5 | 0,873 | -10,4 | 0,9843 | -10,9 | 0,031 | 0,027 | 0,05 |
| 40 | 0,855 | -8,26 | 0,9759 | -13,7 | 0,048 | 0,042 | 0,05 |
| 50 | 0,840 | -6,55 | 0,9631 | -17,1 | 0,072 | 0,063 | 0,05 |
| 63 | 0,826 | -5,19 | 0,9438 | -21,3 | 0,109 | 0,094 | 0,05 |
| 80 | 0,816 | -4,09 | 0,9149 | -26,5 | 0,163 | 0,137 | 0,05 |
| 100 | 0,810 | -3,21 | 0,8726 | -32,8 | 0,239 | 0,197 | 0,05 |
| 125 | 0,809 | -2,50 | 0,8122 | -40,3 | 0,340 | 0,275 | 0,05 |
| 160 | 0,814 | -1,91 | 0,7291 | -49,0 | 0,468 | 0,372 | 0,05 |
| 200 | 0,828 | -1,43 | 0,6210 | -58,8 | 0,614 | 0,483 | 0,05 |
| 250 | 0,855 | -1,03 | 0,4893 | -69,1 | 0,761 | 0,598 | 0,05 |
| 315 | 0,900 | -0,679 | 0,3401 | -78,7 | 0,884 | 0,705 | 0,05 |
| 400 | 0,975 | -0,369 | 0,1842 | -83,2 | 0,966 | 0,793 | 0,05 |
| 500 | 1,11 | -0,0854 | 0,0649 | -36,3 | 0,996 | 0,854 | 0,05 |
| 630 | 1,36 | 0,172 | 0,1678 | 21,5 | 0,972 | 0,886 | 0,05 |
| 800 | 1,90 | 0,285 | 0,3240 | 12,0 | 0,895 | 0,891 | 0,05 |
| 1000 | 2,64 | -0,711 | 0,4815 | -12,4 | 0,768 | 0,869 | 0,05 |
| 1250 | 0,931 | -1,31 | 0,5617 | -58,9 | 0,684 | 0,846 | 0,05 |
| 1600 | 0,734 | -0,130 | 0,1701 | -149,5 | 0,971 | 0,891 | 0,05 |
| 2000 | 1,65 | -0,236 | 0,2602 | -14,8 | 0,932 | 0,931 | 0,05 |
| 2500 | 0,844 | -0,385 | 0,2203 | -100,3 | 0,951 | 0,934 | 0,05 |
| 3150 | 1,63 | -0,143 | 0,2451 | -9,7 | 0,940 | 0,947 | 0,05 |
| 4000 | 1,11 | 0,0420 | 0,0557 | 19,8 | 0,997 | 0,952 | 0,05 |
| 5000 | 0,959 | 5,73·10^-4 | 0,0212 | 179,2 | 1,000 | 0,957 | 0,06 |
| 6300 | 1,13 | 0,0554 | 0,0670 | 21,3 | 0,996 | 0,960 | 0,07 |
| 8000 | 1,07 | -0,280 | 0,1386 | -67,5 | 0,981 | 0,963 | 0,08 |
| 10000 | 1,18 | -0,165 | 0,1130 | -37,5 | 0,987 | 0,966 | 0,09 |
| 12500 | 1,01 | -0,144 | 0,0715 | -83,5 | 0,995 | 0,969 | 0,10 |
| 16000 | 1,05 | -0,137 | 0,0708 | -66,7 | 0,995 | 0,971 | 0,11 |
| 20000 | 1,08 | -0,0359 | 0,0405 | -24,3 | 0,998 | 0,973 | 0,12 |

</details>

### `lana_roca_32_100_camara200` · Lana de roca 32 kg/m³, 100 mm, con 200 mm de cámara (techo o nube)

Uso: techo. Confianza: **media**.

Clase de fase: `sigma_miki` (≈ 7,8° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (Miki): 100,0 mm, σ = 9500 Pa·s/m²
2. Cámara de aire 200 mm

Fondo: pared rígida.

Fuentes: Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,54 | -8,46 | 0,9597 | -13,1 | 0,079 | 0,058 | 0,05 |
| 25 | 1,50 | -6,73 | 0,9400 | -16,1 | 0,116 | 0,087 | 0,05 |
| 31,5 | 1,47 | -5,35 | 0,9116 | -19,8 | 0,169 | 0,127 | 0,05 |
| 40 | 1,44 | -4,25 | 0,8716 | -24,0 | 0,240 | 0,183 | 0,05 |
| 50 | 1,42 | -3,36 | 0,8173 | -28,7 | 0,332 | 0,257 | 0,05 |
| 63 | 1,41 | -2,64 | 0,7470 | -33,6 | 0,442 | 0,349 | 0,05 |
| 80 | 1,41 | -2,05 | 0,6614 | -38,3 | 0,563 | 0,456 | 0,05 |
| 100 | 1,42 | -1,58 | 0,5646 | -42,0 | 0,681 | 0,568 | 0,05 |
| 125 | 1,45 | -1,18 | 0,4654 | -43,5 | 0,783 | 0,675 | 0,05 |
| 160 | 1,50 | -0,862 | 0,3770 | -40,8 | 0,858 | 0,765 | 0,05 |
| 200 | 1,59 | -0,605 | 0,3177 | -32,6 | 0,899 | 0,833 | 0,05 |
| 250 | 1,73 | -0,420 | 0,3054 | -21,1 | 0,907 | 0,876 | 0,05 |
| 315 | 1,95 | -0,359 | 0,3414 | -13,8 | 0,883 | 0,896 | 0,05 |
| 400 | 2,19 | -0,571 | 0,4078 | -15,4 | 0,834 | 0,895 | 0,05 |
| 500 | 2,00 | -1,18 | 0,4797 | -28,2 | 0,770 | 0,881 | 0,05 |
| 630 | 1,06 | -1,08 | 0,4668 | -59,2 | 0,782 | 0,877 | 0,05 |
| 800 | 1,11 | -0,223 | 0,1170 | -58,0 | 0,986 | 0,921 | 0,05 |
| 1000 | 1,45 | -0,564 | 0,2871 | -38,5 | 0,918 | 0,938 | 0,05 |
| 1250 | 1,08 | -0,343 | 0,1671 | -67,9 | 0,972 | 0,941 | 0,05 |
| 1600 | 1,39 | -0,446 | 0,2443 | -38,0 | 0,940 | 0,948 | 0,05 |
| 2000 | 1,26 | -0,222 | 0,1502 | -35,0 | 0,977 | 0,951 | 0,05 |
| 2500 | 1,17 | -0,156 | 0,1072 | -37,8 | 0,989 | 0,953 | 0,05 |
| 3150 | 1,21 | -0,183 | 0,1244 | -37,0 | 0,985 | 0,956 | 0,05 |
| 4000 | 1,08 | -0,212 | 0,1085 | -62,8 | 0,988 | 0,959 | 0,05 |
| 5000 | 1,11 | -0,193 | 0,1040 | -56,0 | 0,989 | 0,961 | 0,06 |
| 6300 | 1,08 | -0,131 | 0,0726 | -56,3 | 0,995 | 0,963 | 0,07 |
| 8000 | 1,07 | -0,121 | 0,0670 | -57,4 | 0,996 | 0,965 | 0,08 |
| 10000 | 1,07 | -0,108 | 0,0632 | -52,7 | 0,996 | 0,968 | 0,09 |
| 12500 | 1,06 | -0,0853 | 0,0498 | -54,0 | 0,998 | 0,970 | 0,10 |
| 16000 | 1,05 | -0,0781 | 0,0448 | -56,1 | 0,998 | 0,972 | 0,11 |
| 20000 | 1,04 | -0,0658 | 0,0386 | -54,7 | 0,999 | 0,974 | 0,12 |

</details>

### `trampa_graves_roca_200_camara100` · Trampa de graves porosa: lana de roca 40 kg/m³, 200 mm + 100 mm de aire

Uso: tratamiento. Confianza: **media**.

Clase de fase: `sigma_miki` (≈ 7,8° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (Miki): 200,0 mm, σ = 10300 Pa·s/m²
2. Cámara de aire 100 mm

Fondo: pared rígida.

Fuentes: Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 2,28 | -7,93 | 0,9361 | -13,3 | 0,124 | 0,144 | 0,05 |
| 25 | 2,21 | -6,36 | 0,9087 | -16,0 | 0,174 | 0,202 | 0,05 |
| 31,5 | 2,16 | -5,11 | 0,8723 | -19,0 | 0,239 | 0,274 | 0,05 |
| 40 | 2,11 | -4,11 | 0,8261 | -22,0 | 0,318 | 0,359 | 0,05 |
| 50 | 2,06 | -3,31 | 0,7707 | -25,0 | 0,406 | 0,454 | 0,05 |
| 63 | 2,03 | -2,67 | 0,7088 | -27,5 | 0,498 | 0,551 | 0,05 |
| 80 | 2,01 | -2,17 | 0,6451 | -29,3 | 0,584 | 0,642 | 0,05 |
| 100 | 1,99 | -1,78 | 0,5852 | -30,1 | 0,658 | 0,720 | 0,05 |
| 125 | 1,98 | -1,49 | 0,5346 | -30,1 | 0,714 | 0,780 | 0,05 |
| 160 | 1,97 | -1,28 | 0,4966 | -29,6 | 0,753 | 0,824 | 0,05 |
| 200 | 1,93 | -1,15 | 0,4706 | -29,6 | 0,779 | 0,852 | 0,05 |
| 250 | 1,85 | -1,08 | 0,4512 | -31,1 | 0,796 | 0,871 | 0,05 |
| 315 | 1,71 | -1,02 | 0,4284 | -34,5 | 0,816 | 0,883 | 0,05 |
| 400 | 1,55 | -0,905 | 0,3912 | -39,3 | 0,847 | 0,896 | 0,05 |
| 500 | 1,43 | -0,742 | 0,3371 | -43,2 | 0,886 | 0,911 | 0,05 |
| 630 | 1,39 | -0,591 | 0,2877 | -42,7 | 0,917 | 0,924 | 0,05 |
| 800 | 1,38 | -0,532 | 0,2683 | -41,7 | 0,928 | 0,932 | 0,05 |
| 1000 | 1,30 | -0,488 | 0,2431 | -46,7 | 0,941 | 0,937 | 0,05 |
| 1250 | 1,27 | -0,388 | 0,2051 | -45,7 | 0,958 | 0,943 | 0,05 |
| 1600 | 1,22 | -0,352 | 0,1849 | -48,9 | 0,966 | 0,947 | 0,05 |
| 2000 | 1,20 | -0,305 | 0,1638 | -49,2 | 0,973 | 0,950 | 0,05 |
| 2500 | 1,17 | -0,263 | 0,1435 | -50,0 | 0,979 | 0,953 | 0,05 |
| 3150 | 1,15 | -0,227 | 0,1251 | -51,0 | 0,984 | 0,956 | 0,05 |
| 4000 | 1,13 | -0,195 | 0,1091 | -51,5 | 0,988 | 0,958 | 0,05 |
| 5000 | 1,11 | -0,168 | 0,0951 | -52,2 | 0,991 | 0,960 | 0,06 |
| 6300 | 1,10 | -0,146 | 0,0830 | -52,8 | 0,993 | 0,962 | 0,07 |
| 8000 | 1,08 | -0,126 | 0,0722 | -53,3 | 0,995 | 0,965 | 0,08 |
| 10000 | 1,07 | -0,109 | 0,0628 | -53,8 | 0,996 | 0,967 | 0,09 |
| 12500 | 1,06 | -0,0943 | 0,0546 | -54,2 | 0,997 | 0,969 | 0,10 |
| 16000 | 1,05 | -0,0815 | 0,0474 | -54,5 | 0,998 | 0,971 | 0,11 |
| 20000 | 1,05 | -0,0705 | 0,0411 | -54,8 | 0,998 | 0,974 | 0,12 |

</details>

### `lana_vidrio_16_75` · Lana de vidrio 16 kg/m³, 75 mm

Uso: tratamiento. Confianza: **media**.

Clase de fase: `sigma_miki` (≈ 7,8° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (Miki): 75,0 mm, σ = 6900 Pa·s/m²

Fondo: pared rígida.

Fuentes: Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).; Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik).

Contraste con la α publicada de Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik). (predicción (sin ajuste); error medio 0,111, máximo 0,211):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,24 | 0,48 | 0,74 | 0,90 | 0,94 | 0,96 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,968 | -27,0 | 0,9974 | -4,2 | 0,005 | 0,013 | 0,05 |
| 25 | 0,957 | -21,5 | 0,9959 | -5,3 | 0,008 | 0,020 | 0,05 |
| 31,5 | 0,933 | -17,1 | 0,9937 | -6,7 | 0,013 | 0,030 | 0,05 |
| 40 | 0,900 | -13,6 | 0,9905 | -8,3 | 0,019 | 0,045 | 0,05 |
| 50 | 0,862 | -10,9 | 0,9857 | -10,4 | 0,028 | 0,065 | 0,05 |
| 63 | 0,822 | -8,67 | 0,9788 | -13,0 | 0,042 | 0,093 | 0,05 |
| 80 | 0,781 | -6,91 | 0,9689 | -16,3 | 0,061 | 0,130 | 0,05 |
| 100 | 0,741 | -5,51 | 0,9546 | -20,2 | 0,089 | 0,178 | 0,05 |
| 125 | 0,704 | -4,38 | 0,9341 | -25,1 | 0,127 | 0,238 | 0,05 |
| 160 | 0,671 | -3,47 | 0,9052 | -31,1 | 0,181 | 0,309 | 0,05 |
| 200 | 0,643 | -2,74 | 0,8646 | -38,4 | 0,253 | 0,391 | 0,05 |
| 250 | 0,622 | -2,13 | 0,8086 | -47,3 | 0,346 | 0,479 | 0,05 |
| 315 | 0,609 | -1,64 | 0,7331 | -57,9 | 0,463 | 0,572 | 0,05 |
| 400 | 0,608 | -1,22 | 0,6348 | -70,6 | 0,597 | 0,662 | 0,05 |
| 500 | 0,622 | -0,863 | 0,5128 | -85,6 | 0,737 | 0,746 | 0,05 |
| 630 | 0,659 | -0,550 | 0,3703 | -103,4 | 0,863 | 0,817 | 0,05 |
| 800 | 0,733 | -0,267 | 0,2156 | -126,2 | 0,954 | 0,871 | 0,05 |
| 1000 | 0,875 | -0,0129 | 0,0670 | -173,7 | 0,996 | 0,908 | 0,05 |
| 1250 | 1,15 | 0,168 | 0,1042 | 43,8 | 0,989 | 0,928 | 0,05 |
| 1600 | 1,56 | 0,0305 | 0,2194 | 2,4 | 0,952 | 0,937 | 0,05 |
| 2000 | 1,45 | -0,518 | 0,2740 | -37,1 | 0,925 | 0,941 | 0,05 |
| 2500 | 0,948 | -0,408 | 0,2066 | -85,5 | 0,957 | 0,951 | 0,05 |
| 3150 | 0,974 | -0,00524 | 0,0136 | -168,6 | 1,000 | 0,961 | 0,05 |
| 4000 | 1,30 | -0,189 | 0,1547 | -27,2 | 0,976 | 0,959 | 0,05 |
| 5000 | 0,946 | -0,130 | 0,0720 | -108,9 | 0,995 | 0,961 | 0,06 |
| 6300 | 1,17 | -0,182 | 0,1153 | -41,5 | 0,987 | 0,966 | 0,07 |
| 8000 | 1,11 | -0,0194 | 0,0509 | -9,9 | 0,997 | 0,968 | 0,08 |
| 10000 | 1,06 | -0,0204 | 0,0300 | -18,7 | 0,999 | 0,970 | 0,09 |
| 12500 | 1,09 | -0,0517 | 0,0496 | -28,5 | 0,998 | 0,973 | 0,10 |
| 16000 | 1,02 | -0,0837 | 0,0423 | -76,3 | 0,998 | 0,975 | 0,11 |
| 20000 | 1,04 | -0,0764 | 0,0421 | -60,5 | 0,998 | 0,977 | 0,12 |

</details>

### `lana_vidrio_16_100` · Lana de vidrio 16 kg/m³, 100 mm

Uso: tratamiento. Confianza: **media**.

Clase de fase: `sigma_miki` (≈ 7,8° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (Miki): 100,0 mm, σ = 6900 Pa·s/m²

Fondo: pared rígida.

Fuentes: Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).; Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik).

Contraste con la α publicada de Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik). (predicción (sin ajuste); error medio 0,102, máximo 0,234):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,34 | 0,63 | 0,86 | 0,94 | 0,95 | 0,96 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,962 | -20,3 | 0,9954 | -5,6 | 0,009 | 0,021 | 0,05 |
| 25 | 0,948 | -16,2 | 0,9928 | -7,1 | 0,014 | 0,032 | 0,05 |
| 31,5 | 0,926 | -12,9 | 0,9890 | -8,8 | 0,022 | 0,048 | 0,05 |
| 40 | 0,898 | -10,2 | 0,9833 | -11,1 | 0,033 | 0,070 | 0,05 |
| 50 | 0,868 | -8,16 | 0,9749 | -13,8 | 0,050 | 0,101 | 0,05 |
| 63 | 0,837 | -6,49 | 0,9625 | -17,2 | 0,074 | 0,142 | 0,05 |
| 80 | 0,807 | -5,16 | 0,9445 | -21,4 | 0,108 | 0,195 | 0,05 |
| 100 | 0,780 | -4,10 | 0,9185 | -26,6 | 0,156 | 0,262 | 0,05 |
| 125 | 0,756 | -3,24 | 0,8815 | -32,8 | 0,223 | 0,343 | 0,05 |
| 160 | 0,738 | -2,54 | 0,8298 | -40,3 | 0,311 | 0,434 | 0,05 |
| 200 | 0,726 | -1,97 | 0,7595 | -49,1 | 0,423 | 0,532 | 0,05 |
| 250 | 0,725 | -1,50 | 0,6674 | -59,4 | 0,555 | 0,630 | 0,05 |
| 315 | 0,736 | -1,11 | 0,5527 | -70,9 | 0,694 | 0,723 | 0,05 |
| 400 | 0,766 | -0,771 | 0,4182 | -83,3 | 0,825 | 0,803 | 0,05 |
| 500 | 0,824 | -0,480 | 0,2712 | -95,4 | 0,926 | 0,865 | 0,05 |
| 630 | 0,928 | -0,230 | 0,1239 | -100,6 | 0,985 | 0,908 | 0,05 |
| 800 | 1,11 | -0,0398 | 0,0556 | -18,8 | 0,997 | 0,933 | 0,05 |
| 1000 | 1,39 | -0,0100 | 0,1629 | -1,2 | 0,973 | 0,943 | 0,05 |
| 1250 | 1,55 | -0,309 | 0,2449 | -22,5 | 0,940 | 0,945 | 0,05 |
| 1600 | 1,22 | -0,520 | 0,2473 | -54,0 | 0,939 | 0,947 | 0,05 |
| 2000 | 0,979 | -0,265 | 0,1332 | -86,9 | 0,982 | 0,954 | 0,05 |
| 2500 | 1,16 | -0,0574 | 0,0786 | -18,2 | 0,994 | 0,958 | 0,05 |
| 3150 | 1,15 | -0,285 | 0,1484 | -54,6 | 0,978 | 0,957 | 0,05 |
| 4000 | 1,07 | -0,0746 | 0,0493 | -44,9 | 0,998 | 0,961 | 0,05 |
| 5000 | 1,06 | -0,184 | 0,0930 | -67,9 | 0,991 | 0,964 | 0,06 |
| 6300 | 1,11 | -0,143 | 0,0845 | -49,5 | 0,993 | 0,966 | 0,07 |
| 8000 | 1,09 | -0,117 | 0,0699 | -49,9 | 0,995 | 0,969 | 0,08 |
| 10000 | 1,04 | -0,101 | 0,0539 | -63,6 | 0,997 | 0,971 | 0,09 |
| 12500 | 1,06 | -0,0654 | 0,0425 | -46,4 | 0,998 | 0,973 | 0,10 |
| 16000 | 1,05 | -0,0566 | 0,0356 | -49,3 | 0,999 | 0,975 | 0,11 |
| 20000 | 1,03 | -0,0593 | 0,0337 | -58,2 | 0,999 | 0,977 | 0,12 |

</details>

### `lana_vidrio_32_25_jca` · Lana de vidrio 32 kg/m³, 25 mm (JCA)

Uso: tratamiento. Confianza: **media**. JCA de literatura sin contraste de fase propio. Contraste de absorción con lana de vidrio de 24 kg/m³ y 25 mm (densidad próxima, no idéntica).

Clase de fase: `jca_literatura` (≈ 24,1° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (JCA): 25,0 mm, σ = 16800 Pa·s/m², φ = 0,990, α∞ = 1,0100, Λ = 132 µm, Λ' = 237 µm

Fondo: pared rígida.

Fuentes: M. M. Ballesteros Villarreal, J. Brunskog y M. Bolberg, "Compilation of reference values in selected porous materials for sound propagation in finite element modelling", Forum Acusticum 2023, DOI 10.61782/fa.2023.0635 (melamina: Kino y Ueno, Applied Acoustics 69, 2008).; D. L. Johnson, J. Koplik y R. Dashen, J. Fluid Mech. 176 (1987); Y. Champoux y J.-F. Allard, J. Appl. Phys. 70 (1991); J.-F. Allard y N. Atalla, Propagation of Sound in Porous Media, 2.ª ed., Wiley (2009).; Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik).

Contraste con la α publicada de Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik). (predicción (sin ajuste); error medio 0,122, máximo 0,199):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,07 | 0,18 | 0,36 | 0,57 | 0,76 | 0,87 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,27 | -79,1 | 0,9996 | -1,4 | 0,001 | 0,002 | 0,05 |
| 25 | 1,27 | -62,8 | 0,9994 | -1,8 | 0,001 | 0,003 | 0,05 |
| 31,5 | 1,27 | -49,9 | 0,9990 | -2,3 | 0,002 | 0,005 | 0,05 |
| 40 | 1,27 | -39,7 | 0,9984 | -2,9 | 0,003 | 0,008 | 0,05 |
| 50 | 1,27 | -31,5 | 0,9975 | -3,6 | 0,005 | 0,012 | 0,05 |
| 63 | 1,26 | -25,1 | 0,9960 | -4,6 | 0,008 | 0,019 | 0,05 |
| 80 | 1,25 | -20,0 | 0,9938 | -5,7 | 0,012 | 0,029 | 0,05 |
| 100 | 1,24 | -15,9 | 0,9904 | -7,1 | 0,019 | 0,043 | 0,05 |
| 125 | 1,22 | -12,7 | 0,9853 | -8,9 | 0,029 | 0,064 | 0,05 |
| 160 | 1,19 | -10,2 | 0,9779 | -11,1 | 0,044 | 0,093 | 0,05 |
| 200 | 1,14 | -8,19 | 0,9676 | -13,7 | 0,064 | 0,131 | 0,05 |
| 250 | 1,08 | -6,61 | 0,9538 | -16,8 | 0,090 | 0,178 | 0,05 |
| 315 | 1,01 | -5,35 | 0,9364 | -20,5 | 0,123 | 0,234 | 0,05 |
| 400 | 0,912 | -4,34 | 0,9153 | -24,9 | 0,162 | 0,295 | 0,05 |
| 500 | 0,811 | -3,52 | 0,8904 | -30,3 | 0,207 | 0,361 | 0,05 |
| 630 | 0,712 | -2,84 | 0,8605 | -36,9 | 0,259 | 0,430 | 0,05 |
| 800 | 0,625 | -2,26 | 0,8234 | -45,1 | 0,322 | 0,501 | 0,05 |
| 1000 | 0,555 | -1,78 | 0,7754 | -55,3 | 0,399 | 0,573 | 0,05 |
| 1250 | 0,506 | -1,36 | 0,7126 | -68,0 | 0,492 | 0,642 | 0,05 |
| 1600 | 0,476 | -0,995 | 0,6316 | -83,8 | 0,601 | 0,708 | 0,05 |
| 2000 | 0,467 | -0,672 | 0,5311 | -103,8 | 0,718 | 0,766 | 0,05 |
| 2500 | 0,485 | -0,370 | 0,4143 | -130,4 | 0,828 | 0,815 | 0,05 |
| 3150 | 0,547 | -0,0669 | 0,2958 | -169,1 | 0,912 | 0,853 | 0,05 |
| 4000 | 0,715 | 0,264 | 0,2238 | 128,4 | 0,950 | 0,878 | 0,05 |
| 5000 | 1,23 | 0,569 | 0,2667 | 53,4 | 0,929 | 0,891 | 0,06 |
| 6300 | 2,02 | -0,384 | 0,3586 | -13,3 | 0,871 | 0,894 | 0,07 |
| 8000 | 0,780 | -0,647 | 0,3610 | -88,8 | 0,870 | 0,908 | 0,08 |
| 10000 | 0,636 | 0,132 | 0,2362 | 155,4 | 0,944 | 0,937 | 0,09 |
| 12500 | 1,80 | -0,0145 | 0,2860 | -0,7 | 0,918 | 0,949 | 0,10 |
| 16000 | 0,645 | -0,0799 | 0,2207 | -164,5 | 0,951 | 0,950 | 0,11 |
| 20000 | 1,39 | -0,466 | 0,2490 | -39,2 | 0,938 | 0,958 | 0,12 |

</details>

### `lana_vidrio_32_50_jca` · Lana de vidrio 32 kg/m³, 50 mm (JCA)

Uso: tratamiento. Confianza: **media**.

Clase de fase: `jca_literatura` (≈ 24,1° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (JCA): 50,0 mm, σ = 16800 Pa·s/m², φ = 0,990, α∞ = 1,0100, Λ = 132 µm, Λ' = 237 µm

Fondo: pared rígida.

Fuentes: M. M. Ballesteros Villarreal, J. Brunskog y M. Bolberg, "Compilation of reference values in selected porous materials for sound propagation in finite element modelling", Forum Acusticum 2023, DOI 10.61782/fa.2023.0635 (melamina: Kino y Ueno, Applied Acoustics 69, 2008).; D. L. Johnson, J. Koplik y R. Dashen, J. Fluid Mech. 176 (1987); Y. Champoux y J.-F. Allard, J. Appl. Phys. 70 (1991); J.-F. Allard y N. Atalla, Propagation of Sound in Porous Media, 2.ª ed., Wiley (2009).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,15 | -39,5 | 0,9985 | -2,9 | 0,003 | 0,006 | 0,05 |
| 25 | 1,14 | -31,4 | 0,9977 | -3,6 | 0,005 | 0,010 | 0,05 |
| 31,5 | 1,14 | -25,0 | 0,9963 | -4,6 | 0,007 | 0,016 | 0,05 |
| 40 | 1,14 | -19,8 | 0,9942 | -5,8 | 0,011 | 0,024 | 0,05 |
| 50 | 1,14 | -15,8 | 0,9909 | -7,2 | 0,018 | 0,037 | 0,05 |
| 63 | 1,14 | -12,5 | 0,9858 | -9,0 | 0,028 | 0,056 | 0,05 |
| 80 | 1,13 | -9,98 | 0,9780 | -11,3 | 0,044 | 0,083 | 0,05 |
| 100 | 1,13 | -7,95 | 0,9661 | -14,1 | 0,067 | 0,122 | 0,05 |
| 125 | 1,12 | -6,34 | 0,9487 | -17,4 | 0,100 | 0,173 | 0,05 |
| 160 | 1,10 | -5,07 | 0,9239 | -21,4 | 0,146 | 0,238 | 0,05 |
| 200 | 1,08 | -4,06 | 0,8902 | -26,0 | 0,208 | 0,315 | 0,05 |
| 250 | 1,05 | -3,26 | 0,8467 | -31,2 | 0,283 | 0,400 | 0,05 |
| 315 | 1,01 | -2,62 | 0,7932 | -37,2 | 0,371 | 0,489 | 0,05 |
| 400 | 0,972 | -2,11 | 0,7300 | -43,9 | 0,467 | 0,576 | 0,05 |
| 500 | 0,927 | -1,68 | 0,6570 | -51,5 | 0,568 | 0,656 | 0,05 |
| 630 | 0,888 | -1,31 | 0,5733 | -60,1 | 0,671 | 0,729 | 0,05 |
| 800 | 0,861 | -0,999 | 0,4776 | -69,7 | 0,772 | 0,792 | 0,05 |
| 1000 | 0,855 | -0,722 | 0,3699 | -80,1 | 0,863 | 0,844 | 0,05 |
| 1250 | 0,881 | -0,475 | 0,2526 | -89,9 | 0,936 | 0,885 | 0,05 |
| 1600 | 0,955 | -0,258 | 0,1329 | -92,4 | 0,982 | 0,915 | 0,05 |
| 2000 | 1,11 | -0,0982 | 0,0702 | -38,8 | 0,995 | 0,933 | 0,05 |
| 2500 | 1,36 | -0,122 | 0,1596 | -15,9 | 0,975 | 0,941 | 0,05 |
| 3150 | 1,35 | -0,457 | 0,2402 | -41,6 | 0,942 | 0,942 | 0,05 |
| 4000 | 0,934 | -0,419 | 0,2142 | -86,7 | 0,954 | 0,947 | 0,05 |
| 5000 | 0,929 | -0,0162 | 0,0377 | -166,6 | 0,999 | 0,959 | 0,06 |
| 6300 | 1,29 | -0,215 | 0,1572 | -31,2 | 0,975 | 0,961 | 0,07 |
| 8000 | 0,890 | -0,0686 | 0,0687 | -146,0 | 0,995 | 0,962 | 0,08 |
| 10000 | 1,12 | -0,261 | 0,1344 | -58,1 | 0,982 | 0,967 | 0,09 |
| 12500 | 1,21 | -0,0509 | 0,0969 | -12,5 | 0,991 | 0,971 | 0,10 |
| 16000 | 1,18 | -0,0411 | 0,0835 | -12,0 | 0,993 | 0,974 | 0,11 |
| 20000 | 1,06 | -0,151 | 0,0789 | -63,5 | 0,994 | 0,976 | 0,12 |

</details>

### `lana_vidrio_48_50` · Panel de lana de vidrio 48 kg/m³, 50 mm (tipo Owens Corning 703)

Uso: tratamiento. Confianza: **media**. σ = 16 kPa·s/m² de una fibra mineral de 44 kg/m³ (densidad próxima al 703, 48 kg/m³). Predicción, sin ajuste.

Clase de fase: `sigma_miki` (≈ 7,8° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (Miki): 50,8 mm, σ = 16000 Pa·s/m²

Fondo: pared rígida.

Fuentes: Informe NRC IR-761 (National Research Council of Canada): fibra mineral M2, 44,2 kg/m³, resistividad 16 kPa·s/m² (citado en gearspace.com, hilo sobre resistividad al flujo).; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).; E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (predicción (sin ajuste); error medio 0,177, máximo 0,457):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,15 | 0,36 | 0,65 | 0,88 | 0,94 | 0,95 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,936 | -39,9 | 0,9988 | -2,9 | 0,002 | 0,005 | 0,05 |
| 25 | 0,978 | -31,7 | 0,9981 | -3,6 | 0,004 | 0,009 | 0,05 |
| 31,5 | 0,997 | -25,2 | 0,9969 | -4,5 | 0,006 | 0,014 | 0,05 |
| 40 | 0,999 | -20,0 | 0,9951 | -5,7 | 0,010 | 0,021 | 0,05 |
| 50 | 0,989 | -15,9 | 0,9923 | -7,1 | 0,015 | 0,033 | 0,05 |
| 63 | 0,971 | -12,7 | 0,9882 | -9,0 | 0,024 | 0,049 | 0,05 |
| 80 | 0,947 | -10,1 | 0,9819 | -11,2 | 0,036 | 0,072 | 0,05 |
| 100 | 0,921 | -8,04 | 0,9727 | -14,0 | 0,054 | 0,104 | 0,05 |
| 125 | 0,894 | -6,40 | 0,9590 | -17,4 | 0,080 | 0,148 | 0,05 |
| 160 | 0,868 | -5,08 | 0,9389 | -21,7 | 0,118 | 0,205 | 0,05 |
| 200 | 0,844 | -4,03 | 0,9099 | -26,8 | 0,172 | 0,275 | 0,05 |
| 250 | 0,825 | -3,18 | 0,8687 | -33,0 | 0,245 | 0,360 | 0,05 |
| 315 | 0,810 | -2,49 | 0,8115 | -40,3 | 0,341 | 0,456 | 0,05 |
| 400 | 0,804 | -1,93 | 0,7347 | -48,8 | 0,460 | 0,558 | 0,05 |
| 500 | 0,807 | -1,47 | 0,6363 | -58,4 | 0,595 | 0,659 | 0,05 |
| 630 | 0,824 | -1,08 | 0,5173 | -68,5 | 0,732 | 0,750 | 0,05 |
| 800 | 0,861 | -0,757 | 0,3829 | -78,3 | 0,853 | 0,827 | 0,05 |
| 1000 | 0,929 | -0,479 | 0,2438 | -84,5 | 0,941 | 0,884 | 0,05 |
| 1250 | 1,04 | -0,252 | 0,1242 | -73,1 | 0,985 | 0,921 | 0,05 |
| 1600 | 1,23 | -0,107 | 0,1131 | -22,2 | 0,987 | 0,940 | 0,05 |
| 2000 | 1,46 | -0,144 | 0,1953 | -14,0 | 0,962 | 0,946 | 0,05 |
| 2500 | 1,49 | -0,414 | 0,2533 | -31,0 | 0,936 | 0,945 | 0,05 |
| 3150 | 1,18 | -0,490 | 0,2334 | -57,5 | 0,946 | 0,947 | 0,05 |
| 4000 | 1,03 | -0,243 | 0,1196 | -75,7 | 0,986 | 0,953 | 0,05 |
| 5000 | 1,20 | -0,128 | 0,1093 | -28,6 | 0,988 | 0,956 | 0,06 |
| 6300 | 1,12 | -0,274 | 0,1399 | -59,0 | 0,980 | 0,956 | 0,07 |
| 8000 | 1,11 | -0,108 | 0,0745 | -40,4 | 0,994 | 0,961 | 0,08 |
| 10000 | 1,06 | -0,165 | 0,0848 | -65,6 | 0,993 | 0,962 | 0,09 |
| 12500 | 1,09 | -0,152 | 0,0838 | -56,1 | 0,993 | 0,965 | 0,10 |
| 16000 | 1,07 | -0,126 | 0,0703 | -56,3 | 0,995 | 0,967 | 0,11 |
| 20000 | 1,05 | -0,0944 | 0,0519 | -59,9 | 0,997 | 0,969 | 0,12 |

</details>

### `lana_roca_160_40_jca` · Panel rígido de lana de roca 160 kg/m³, 39 mm (JCA)

Uso: tratamiento. Confianza: **media**.

Clase de fase: `jca_literatura` (≈ 24,1° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (JCA): 39,0 mm, σ = 88400 Pa·s/m², φ = 0,970, α∞ = 1,0100, Λ = 190 µm, Λ' = 480 µm

Fondo: pared rígida.

Fuentes: M. M. Ballesteros Villarreal, J. Brunskog y M. Bolberg, "Compilation of reference values in selected porous materials for sound propagation in finite element modelling", Forum Acusticum 2023, DOI 10.61782/fa.2023.0635 (melamina: Kino y Ueno, Applied Acoustics 69, 2008).; D. L. Johnson, J. Koplik y R. Dashen, J. Fluid Mech. 176 (1987); Y. Champoux y J.-F. Allard, J. Appl. Phys. 70 (1991); J.-F. Allard y N. Atalla, Propagation of Sound in Porous Media, 2.ª ed., Wiley (2009).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 5,23 | -52,1 | 0,9962 | -2,2 | 0,008 | 0,015 | 0,05 |
| 25 | 5,19 | -41,6 | 0,9941 | -2,7 | 0,012 | 0,023 | 0,05 |
| 31,5 | 5,13 | -33,3 | 0,9910 | -3,4 | 0,018 | 0,034 | 0,05 |
| 40 | 5,04 | -26,7 | 0,9865 | -4,1 | 0,027 | 0,050 | 0,05 |
| 50 | 4,91 | -21,5 | 0,9801 | -5,1 | 0,039 | 0,072 | 0,05 |
| 63 | 4,74 | -17,4 | 0,9714 | -6,1 | 0,056 | 0,100 | 0,05 |
| 80 | 4,52 | -14,2 | 0,9603 | -7,3 | 0,078 | 0,135 | 0,05 |
| 100 | 4,26 | -11,6 | 0,9462 | -8,7 | 0,105 | 0,176 | 0,05 |
| 125 | 3,97 | -9,54 | 0,9288 | -10,2 | 0,137 | 0,224 | 0,05 |
| 160 | 3,70 | -7,83 | 0,9070 | -11,9 | 0,177 | 0,278 | 0,05 |
| 200 | 3,45 | -6,44 | 0,8800 | -13,8 | 0,226 | 0,340 | 0,05 |
| 250 | 3,25 | -5,29 | 0,8473 | -15,7 | 0,282 | 0,409 | 0,05 |
| 315 | 3,08 | -4,36 | 0,8092 | -17,6 | 0,345 | 0,479 | 0,05 |
| 400 | 2,95 | -3,63 | 0,7680 | -19,2 | 0,410 | 0,548 | 0,05 |
| 500 | 2,83 | -3,05 | 0,7265 | -20,5 | 0,472 | 0,610 | 0,05 |
| 630 | 2,72 | -2,61 | 0,6875 | -21,6 | 0,527 | 0,662 | 0,05 |
| 800 | 2,60 | -2,27 | 0,6526 | -22,6 | 0,574 | 0,704 | 0,05 |
| 1000 | 2,46 | -2,02 | 0,6220 | -23,9 | 0,613 | 0,737 | 0,05 |
| 1250 | 2,30 | -1,82 | 0,5940 | -25,5 | 0,647 | 0,764 | 0,05 |
| 1600 | 2,12 | -1,66 | 0,5663 | -27,9 | 0,679 | 0,788 | 0,05 |
| 2000 | 1,93 | -1,50 | 0,5363 | -31,0 | 0,712 | 0,811 | 0,05 |
| 2500 | 1,75 | -1,34 | 0,5015 | -34,8 | 0,748 | 0,833 | 0,05 |
| 3150 | 1,58 | -1,17 | 0,4606 | -39,2 | 0,788 | 0,856 | 0,05 |
| 4000 | 1,45 | -1,000 | 0,4144 | -43,6 | 0,828 | 0,877 | 0,05 |
| 5000 | 1,35 | -0,847 | 0,3668 | -47,7 | 0,865 | 0,896 | 0,06 |
| 6300 | 1,28 | -0,718 | 0,3222 | -51,5 | 0,896 | 0,912 | 0,07 |
| 8000 | 1,21 | -0,606 | 0,2799 | -55,7 | 0,922 | 0,925 | 0,08 |
| 10000 | 1,16 | -0,500 | 0,2366 | -59,7 | 0,944 | 0,935 | 0,09 |
| 12500 | 1,12 | -0,412 | 0,1989 | -62,9 | 0,960 | 0,943 | 0,10 |
| 16000 | 1,09 | -0,334 | 0,1636 | -65,5 | 0,973 | 0,949 | 0,11 |
| 20000 | 1,07 | -0,269 | 0,1336 | -67,4 | 0,982 | 0,955 | 0,12 |

</details>

### `melamina_25_jca` · Espuma de melamina 25 mm (JCA)

Uso: tratamiento. Confianza: **alta**.

Clase de fase: `jca_validado` (≈ 5,3° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (JCA): 25,0 mm, σ = 11367 Pa·s/m², φ = 0,990, α∞ = 1,0267, Λ = 91 µm, Λ' = 155 µm

Fondo: pared rígida.

Fuentes: M. Gaborit, L. Jaouen, O. Dazel y P. Göransson, "Statistical characterisation and responses of acoustic screens and two-layers systems", Zenodo, doi:10.5281/zenodo.3967083 (CC BY 4.0): coeficiente de reflexión complejo en tubo y parámetros JCA caracterizados de melamina y lana de vidrio.; D. L. Johnson, J. Koplik y R. Dashen, J. Fluid Mech. 176 (1987); Y. Champoux y J.-F. Allard, J. Appl. Phys. 70 (1991); J.-F. Allard y N. Atalla, Propagation of Sound in Porous Media, 2.ª ed., Wiley (2009).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,630 | -79,0 | 0,9998 | -1,4 | 0,000 | 0,001 | 0,05 |
| 25 | 0,630 | -62,8 | 0,9997 | -1,8 | 0,001 | 0,002 | 0,05 |
| 31,5 | 0,630 | -49,9 | 0,9995 | -2,3 | 0,001 | 0,004 | 0,05 |
| 40 | 0,629 | -39,6 | 0,9992 | -2,9 | 0,002 | 0,006 | 0,05 |
| 50 | 0,629 | -31,5 | 0,9987 | -3,6 | 0,003 | 0,009 | 0,05 |
| 63 | 0,629 | -25,0 | 0,9980 | -4,6 | 0,004 | 0,013 | 0,05 |
| 80 | 0,628 | -19,9 | 0,9968 | -5,8 | 0,006 | 0,021 | 0,05 |
| 100 | 0,627 | -15,8 | 0,9950 | -7,2 | 0,010 | 0,031 | 0,05 |
| 125 | 0,625 | -12,5 | 0,9921 | -9,1 | 0,016 | 0,048 | 0,05 |
| 160 | 0,623 | -9,97 | 0,9877 | -11,4 | 0,024 | 0,071 | 0,05 |
| 200 | 0,619 | -7,93 | 0,9809 | -14,3 | 0,038 | 0,103 | 0,05 |
| 250 | 0,613 | -6,31 | 0,9706 | -17,9 | 0,058 | 0,147 | 0,05 |
| 315 | 0,604 | -5,02 | 0,9555 | -22,2 | 0,087 | 0,203 | 0,05 |
| 400 | 0,590 | -4,00 | 0,9340 | -27,6 | 0,128 | 0,272 | 0,05 |
| 500 | 0,571 | -3,18 | 0,9048 | -34,0 | 0,181 | 0,349 | 0,05 |
| 630 | 0,546 | -2,53 | 0,8668 | -41,6 | 0,249 | 0,430 | 0,05 |
| 800 | 0,514 | -2,00 | 0,8199 | -50,9 | 0,328 | 0,509 | 0,05 |
| 1000 | 0,480 | -1,55 | 0,7634 | -62,1 | 0,417 | 0,581 | 0,05 |
| 1250 | 0,448 | -1,17 | 0,6956 | -76,2 | 0,516 | 0,644 | 0,05 |
| 1600 | 0,425 | -0,832 | 0,6130 | -94,4 | 0,624 | 0,700 | 0,05 |
| 2000 | 0,420 | -0,514 | 0,5130 | -118,5 | 0,737 | 0,750 | 0,05 |
| 2500 | 0,448 | -0,200 | 0,4013 | -152,2 | 0,839 | 0,793 | 0,05 |
| 3150 | 0,542 | 0,137 | 0,3085 | 158,3 | 0,905 | 0,828 | 0,05 |
| 4000 | 0,816 | 0,526 | 0,2944 | 93,1 | 0,913 | 0,852 | 0,05 |
| 5000 | 1,72 | 0,690 | 0,3549 | 29,7 | 0,874 | 0,869 | 0,06 |
| 6300 | 1,71 | -0,854 | 0,3906 | -32,9 | 0,847 | 0,890 | 0,07 |
| 8000 | 0,690 | -0,412 | 0,2961 | -113,3 | 0,912 | 0,927 | 0,08 |
| 10000 | 0,861 | 0,329 | 0,1890 | 102,9 | 0,964 | 0,954 | 0,09 |
| 12500 | 1,47 | -0,480 | 0,2676 | -34,4 | 0,928 | 0,948 | 0,10 |
| 16000 | 0,825 | 0,134 | 0,1204 | 138,2 | 0,986 | 0,956 | 0,11 |
| 20000 | 1,02 | -0,360 | 0,1758 | -76,5 | 0,969 | 0,965 | 0,12 |

</details>

### `melamina_50_jca` · Espuma de melamina 50 mm (JCA)

Uso: tratamiento. Confianza: **alta**.

Clase de fase: `jca_validado` (≈ 5,3° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (JCA): 50,0 mm, σ = 11367 Pa·s/m², φ = 0,990, α∞ = 1,0267, Λ = 91 µm, Λ' = 155 µm

Fondo: pared rígida.

Fuentes: M. Gaborit, L. Jaouen, O. Dazel y P. Göransson, "Statistical characterisation and responses of acoustic screens and two-layers systems", Zenodo, doi:10.5281/zenodo.3967083 (CC BY 4.0): coeficiente de reflexión complejo en tubo y parámetros JCA caracterizados de melamina y lana de vidrio.; D. L. Johnson, J. Koplik y R. Dashen, J. Fluid Mech. 176 (1987); Y. Champoux y J.-F. Allard, J. Appl. Phys. 70 (1991); J.-F. Allard y N. Atalla, Propagation of Sound in Porous Media, 2.ª ed., Wiley (2009).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,659 | -39,5 | 0,9992 | -2,9 | 0,002 | 0,004 | 0,05 |
| 25 | 0,659 | -31,4 | 0,9987 | -3,6 | 0,003 | 0,007 | 0,05 |
| 31,5 | 0,659 | -24,9 | 0,9979 | -4,6 | 0,004 | 0,011 | 0,05 |
| 40 | 0,659 | -19,8 | 0,9967 | -5,8 | 0,007 | 0,017 | 0,05 |
| 50 | 0,659 | -15,7 | 0,9947 | -7,3 | 0,011 | 0,026 | 0,05 |
| 63 | 0,659 | -12,5 | 0,9917 | -9,1 | 0,017 | 0,040 | 0,05 |
| 80 | 0,658 | -9,91 | 0,9869 | -11,5 | 0,026 | 0,059 | 0,05 |
| 100 | 0,658 | -7,86 | 0,9794 | -14,4 | 0,041 | 0,088 | 0,05 |
| 125 | 0,658 | -6,23 | 0,9679 | -18,0 | 0,063 | 0,128 | 0,05 |
| 160 | 0,658 | -4,94 | 0,9503 | -22,5 | 0,097 | 0,182 | 0,05 |
| 200 | 0,657 | -3,91 | 0,9242 | -28,0 | 0,146 | 0,251 | 0,05 |
| 250 | 0,656 | -3,08 | 0,8864 | -34,6 | 0,214 | 0,334 | 0,05 |
| 315 | 0,655 | -2,42 | 0,8338 | -42,5 | 0,305 | 0,428 | 0,05 |
| 400 | 0,653 | -1,89 | 0,7645 | -51,7 | 0,416 | 0,527 | 0,05 |
| 500 | 0,652 | -1,45 | 0,6779 | -62,3 | 0,540 | 0,623 | 0,05 |
| 630 | 0,654 | -1,08 | 0,5754 | -74,5 | 0,669 | 0,708 | 0,05 |
| 800 | 0,662 | -0,770 | 0,4589 | -88,9 | 0,789 | 0,780 | 0,05 |
| 1000 | 0,686 | -0,487 | 0,3300 | -106,7 | 0,891 | 0,837 | 0,05 |
| 1250 | 0,745 | -0,219 | 0,1911 | -132,2 | 0,963 | 0,879 | 0,05 |
| 1600 | 0,880 | 0,0386 | 0,0668 | 160,9 | 0,996 | 0,908 | 0,05 |
| 2000 | 1,19 | 0,227 | 0,1333 | 44,9 | 0,982 | 0,925 | 0,05 |
| 2500 | 1,65 | -0,0177 | 0,2440 | -1,2 | 0,940 | 0,933 | 0,05 |
| 3150 | 1,30 | -0,574 | 0,2736 | -48,2 | 0,925 | 0,942 | 0,05 |
| 4000 | 0,864 | -0,246 | 0,1495 | -111,3 | 0,978 | 0,956 | 0,05 |
| 5000 | 1,14 | 0,142 | 0,0943 | 40,7 | 0,991 | 0,961 | 0,06 |
| 6300 | 1,18 | -0,342 | 0,1745 | -53,8 | 0,970 | 0,956 | 0,07 |
| 8000 | 1,07 | 0,0660 | 0,0480 | 39,6 | 0,998 | 0,964 | 0,08 |
| 10000 | 1,01 | -0,171 | 0,0847 | -82,5 | 0,993 | 0,967 | 0,09 |
| 12500 | 1,12 | -0,173 | 0,0995 | -50,1 | 0,990 | 0,969 | 0,10 |
| 16000 | 1,10 | -0,136 | 0,0796 | -50,8 | 0,994 | 0,971 | 0,11 |
| 20000 | 1,04 | -0,0585 | 0,0350 | -53,3 | 0,999 | 0,973 | 0,12 |

</details>

### `melamina_100_jca` · Espuma de melamina 100 mm (JCA)

Uso: tratamiento. Confianza: **alta**.

Clase de fase: `jca_validado` (≈ 5,3° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (JCA): 100,0 mm, σ = 11367 Pa·s/m², φ = 0,990, α∞ = 1,0267, Λ = 91 µm, Λ' = 155 µm

Fondo: pared rígida.

Fuentes: M. Gaborit, L. Jaouen, O. Dazel y P. Göransson, "Statistical characterisation and responses of acoustic screens and two-layers systems", Zenodo, doi:10.5281/zenodo.3967083 (CC BY 4.0): coeficiente de reflexión complejo en tubo y parámetros JCA caracterizados de melamina y lana de vidrio.; D. L. Johnson, J. Koplik y R. Dashen, J. Fluid Mech. 176 (1987); Y. Champoux y J.-F. Allard, J. Appl. Phys. 70 (1991); J.-F. Allard y N. Atalla, Propagation of Sound in Porous Media, 2.ª ed., Wiley (2009).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,02 | -19,7 | 0,9948 | -5,8 | 0,010 | 0,021 | 0,05 |
| 25 | 1,02 | -15,7 | 0,9918 | -7,3 | 0,016 | 0,033 | 0,05 |
| 31,5 | 1,02 | -12,5 | 0,9871 | -9,1 | 0,026 | 0,050 | 0,05 |
| 40 | 1,02 | -9,89 | 0,9798 | -11,4 | 0,040 | 0,075 | 0,05 |
| 50 | 1,02 | -7,85 | 0,9685 | -14,3 | 0,062 | 0,111 | 0,05 |
| 63 | 1,02 | -6,22 | 0,9512 | -17,8 | 0,095 | 0,160 | 0,05 |
| 80 | 1,02 | -4,93 | 0,9254 | -22,0 | 0,144 | 0,226 | 0,05 |
| 100 | 1,02 | -3,90 | 0,8881 | -27,1 | 0,211 | 0,308 | 0,05 |
| 125 | 1,02 | -3,08 | 0,8362 | -32,8 | 0,301 | 0,404 | 0,05 |
| 160 | 1,03 | -2,43 | 0,7678 | -39,2 | 0,411 | 0,508 | 0,05 |
| 200 | 1,03 | -1,90 | 0,6834 | -45,9 | 0,533 | 0,612 | 0,05 |
| 250 | 1,04 | -1,48 | 0,5865 | -52,5 | 0,656 | 0,707 | 0,05 |
| 315 | 1,06 | -1,13 | 0,4833 | -58,3 | 0,766 | 0,785 | 0,05 |
| 400 | 1,08 | -0,853 | 0,3808 | -62,3 | 0,855 | 0,846 | 0,05 |
| 500 | 1,12 | -0,624 | 0,2876 | -62,6 | 0,917 | 0,889 | 0,05 |
| 630 | 1,18 | -0,446 | 0,2163 | -56,2 | 0,953 | 0,917 | 0,05 |
| 800 | 1,27 | -0,332 | 0,1873 | -42,3 | 0,965 | 0,934 | 0,05 |
| 1000 | 1,37 | -0,323 | 0,2049 | -33,5 | 0,958 | 0,941 | 0,05 |
| 1250 | 1,35 | -0,420 | 0,2298 | -39,7 | 0,947 | 0,943 | 0,05 |
| 1600 | 1,17 | -0,425 | 0,2071 | -56,8 | 0,957 | 0,945 | 0,05 |
| 2000 | 1,08 | -0,232 | 0,1173 | -64,1 | 0,986 | 0,951 | 0,05 |
| 2500 | 1,22 | -0,155 | 0,1213 | -31,0 | 0,985 | 0,954 | 0,05 |
| 3150 | 1,13 | -0,237 | 0,1255 | -55,6 | 0,984 | 0,956 | 0,05 |
| 4000 | 1,17 | -0,116 | 0,0950 | -31,2 | 0,991 | 0,960 | 0,05 |
| 5000 | 1,10 | -0,126 | 0,0765 | -48,1 | 0,994 | 0,962 | 0,06 |
| 6300 | 1,11 | -0,131 | 0,0799 | -47,2 | 0,994 | 0,964 | 0,07 |
| 8000 | 1,10 | -0,107 | 0,0699 | -43,5 | 0,995 | 0,966 | 0,08 |
| 10000 | 1,11 | -0,0811 | 0,0632 | -35,3 | 0,996 | 0,968 | 0,09 |
| 12500 | 1,09 | -0,0811 | 0,0594 | -38,4 | 0,996 | 0,969 | 0,10 |
| 16000 | 1,09 | -0,0702 | 0,0541 | -36,4 | 0,997 | 0,971 | 0,11 |
| 20000 | 1,08 | -0,0618 | 0,0503 | -34,4 | 0,997 | 0,973 | 0,12 |

</details>

### `melamina_50_jca_kino` · Espuma de melamina 50 mm (JCA, caracterización de Kino y Ueno)

Uso: tratamiento. Confianza: **media**. Variante: frente a las probetas de melamina medidas en tubo da 24° de error de fase (ensayo 39). Las melaminas varían entre fabricantes.

Clase de fase: `jca_literatura` (≈ 24,1° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (JCA): 50,0 mm, σ = 10500 Pa·s/m², φ = 0,995, α∞ = 1,0059, Λ = 240 µm, Λ' = 470 µm

Fondo: pared rígida.

Fuentes: M. M. Ballesteros Villarreal, J. Brunskog y M. Bolberg, "Compilation of reference values in selected porous materials for sound propagation in finite element modelling", Forum Acusticum 2023, DOI 10.61782/fa.2023.0635 (melamina: Kino y Ueno, Applied Acoustics 69, 2008).; D. L. Johnson, J. Koplik y R. Dashen, J. Fluid Mech. 176 (1987); Y. Champoux y J.-F. Allard, J. Appl. Phys. 70 (1991); J.-F. Allard y N. Atalla, Propagation of Sound in Porous Media, 2.ª ed., Wiley (2009).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 2,21 | -39,6 | 0,9972 | -2,9 | 0,006 | 0,012 | 0,05 |
| 25 | 2,19 | -31,6 | 0,9956 | -3,6 | 0,009 | 0,019 | 0,05 |
| 31,5 | 2,15 | -25,2 | 0,9933 | -4,5 | 0,013 | 0,028 | 0,05 |
| 40 | 2,09 | -20,2 | 0,9900 | -5,6 | 0,020 | 0,041 | 0,05 |
| 50 | 2,00 | -16,3 | 0,9852 | -6,9 | 0,029 | 0,059 | 0,05 |
| 63 | 1,89 | -13,1 | 0,9789 | -8,5 | 0,042 | 0,083 | 0,05 |
| 80 | 1,73 | -10,7 | 0,9709 | -10,4 | 0,057 | 0,112 | 0,05 |
| 100 | 1,55 | -8,68 | 0,9614 | -12,7 | 0,076 | 0,145 | 0,05 |
| 125 | 1,35 | -7,08 | 0,9502 | -15,5 | 0,097 | 0,183 | 0,05 |
| 160 | 1,16 | -5,77 | 0,9370 | -18,9 | 0,122 | 0,226 | 0,05 |
| 200 | 0,979 | -4,67 | 0,9209 | -23,2 | 0,152 | 0,275 | 0,05 |
| 250 | 0,834 | -3,77 | 0,8999 | -28,5 | 0,190 | 0,333 | 0,05 |
| 315 | 0,723 | -3,01 | 0,8715 | -35,1 | 0,241 | 0,399 | 0,05 |
| 400 | 0,642 | -2,38 | 0,8324 | -43,2 | 0,307 | 0,474 | 0,05 |
| 500 | 0,586 | -1,86 | 0,7791 | -53,0 | 0,393 | 0,554 | 0,05 |
| 630 | 0,551 | -1,42 | 0,7085 | -65,0 | 0,498 | 0,634 | 0,05 |
| 800 | 0,534 | -1,05 | 0,6185 | -79,5 | 0,618 | 0,709 | 0,05 |
| 1000 | 0,534 | -0,728 | 0,5092 | -97,2 | 0,741 | 0,775 | 0,05 |
| 1250 | 0,558 | -0,436 | 0,3839 | -119,8 | 0,853 | 0,829 | 0,05 |
| 1600 | 0,622 | -0,155 | 0,2510 | -152,3 | 0,937 | 0,871 | 0,05 |
| 2000 | 0,776 | 0,129 | 0,1452 | 145,9 | 0,979 | 0,900 | 0,05 |
| 2500 | 1,18 | 0,353 | 0,1796 | 53,8 | 0,968 | 0,914 | 0,05 |
| 3150 | 1,80 | -0,234 | 0,2958 | -11,6 | 0,913 | 0,916 | 0,05 |
| 4000 | 0,887 | -0,666 | 0,3373 | -80,2 | 0,886 | 0,920 | 0,05 |
| 5000 | 0,637 | 0,0108 | 0,2219 | 177,9 | 0,951 | 0,939 | 0,06 |
| 6300 | 1,59 | 0,190 | 0,2395 | 13,6 | 0,943 | 0,953 | 0,07 |
| 8000 | 0,656 | -0,202 | 0,2391 | -142,7 | 0,943 | 0,953 | 0,08 |
| 10000 | 1,55 | -0,276 | 0,2407 | -20,3 | 0,942 | 0,959 | 0,09 |
| 12500 | 1,15 | 0,380 | 0,1870 | 58,4 | 0,965 | 0,964 | 0,10 |
| 16000 | 1,08 | 0,351 | 0,1705 | 67,6 | 0,971 | 0,970 | 0,11 |
| 20000 | 1,43 | -0,113 | 0,1814 | -12,2 | 0,967 | 0,975 | 0,12 |

</details>

### `lana_vidrio_densa_49_jca` · Lana de vidrio densa (≈ 76 kPa·s/m²), 49 mm (JCA medida)

Uso: tratamiento. Confianza: **alta**.

Clase de fase: `jca_validado` (≈ 5,3° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso (JCA): 49,4 mm, σ = 76100 Pa·s/m², φ = 0,970, α∞ = 1,5000, Λ = 30 µm, Λ' = 64 µm

Fondo: pared rígida.

Fuentes: M. Gaborit, L. Jaouen, O. Dazel y P. Göransson, "Statistical characterisation and responses of acoustic screens and two-layers systems", Zenodo, doi:10.5281/zenodo.3967083 (CC BY 4.0): coeficiente de reflexión complejo en tubo y parámetros JCA caracterizados de melamina y lana de vidrio.; D. L. Johnson, J. Koplik y R. Dashen, J. Fluid Mech. 176 (1987); Y. Champoux y J.-F. Allard, J. Appl. Phys. 70 (1991); J.-F. Allard y N. Atalla, Propagation of Sound in Porous Media, 2.ª ed., Wiley (2009).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 3,07 | -40,8 | 0,9964 | -2,8 | 0,007 | 0,014 | 0,05 |
| 25 | 3,07 | -32,5 | 0,9943 | -3,5 | 0,011 | 0,022 | 0,05 |
| 31,5 | 3,07 | -25,8 | 0,9910 | -4,4 | 0,018 | 0,034 | 0,05 |
| 40 | 3,07 | -20,5 | 0,9859 | -5,5 | 0,028 | 0,052 | 0,05 |
| 50 | 3,06 | -16,3 | 0,9781 | -6,8 | 0,043 | 0,078 | 0,05 |
| 63 | 3,06 | -13,0 | 0,9664 | -8,3 | 0,066 | 0,115 | 0,05 |
| 80 | 3,06 | -10,4 | 0,9493 | -10,2 | 0,099 | 0,165 | 0,05 |
| 100 | 3,06 | -8,28 | 0,9254 | -12,1 | 0,144 | 0,229 | 0,05 |
| 125 | 3,05 | -6,64 | 0,8936 | -14,2 | 0,201 | 0,306 | 0,05 |
| 160 | 3,04 | -5,36 | 0,8545 | -16,2 | 0,270 | 0,390 | 0,05 |
| 200 | 3,02 | -4,36 | 0,8101 | -17,8 | 0,344 | 0,475 | 0,05 |
| 250 | 2,99 | -3,58 | 0,7642 | -19,0 | 0,416 | 0,553 | 0,05 |
| 315 | 2,95 | -2,99 | 0,7208 | -19,7 | 0,480 | 0,618 | 0,05 |
| 400 | 2,89 | -2,55 | 0,6827 | -20,2 | 0,534 | 0,670 | 0,05 |
| 500 | 2,80 | -2,23 | 0,6502 | -20,6 | 0,577 | 0,710 | 0,05 |
| 630 | 2,68 | -1,98 | 0,6220 | -21,4 | 0,613 | 0,741 | 0,05 |
| 800 | 2,52 | -1,79 | 0,5951 | -22,7 | 0,646 | 0,767 | 0,05 |
| 1000 | 2,33 | -1,62 | 0,5658 | -24,6 | 0,680 | 0,792 | 0,05 |
| 1250 | 2,14 | -1,43 | 0,5304 | -27,0 | 0,719 | 0,819 | 0,05 |
| 1600 | 1,96 | -1,23 | 0,4867 | -29,4 | 0,763 | 0,847 | 0,05 |
| 2000 | 1,83 | -1,02 | 0,4377 | -30,9 | 0,808 | 0,874 | 0,05 |
| 2500 | 1,76 | -0,840 | 0,3926 | -30,9 | 0,846 | 0,898 | 0,05 |
| 3150 | 1,71 | -0,704 | 0,3568 | -30,3 | 0,873 | 0,915 | 0,05 |
| 4000 | 1,65 | -0,589 | 0,3238 | -29,5 | 0,895 | 0,927 | 0,05 |
| 5000 | 1,62 | -0,487 | 0,2961 | -27,5 | 0,912 | 0,937 | 0,06 |
| 6300 | 1,60 | -0,411 | 0,2754 | -25,6 | 0,924 | 0,943 | 0,07 |
| 8000 | 1,57 | -0,350 | 0,2591 | -23,6 | 0,933 | 0,948 | 0,08 |
| 10000 | 1,55 | -0,303 | 0,2457 | -21,9 | 0,940 | 0,951 | 0,09 |
| 12500 | 1,53 | -0,267 | 0,2343 | -20,5 | 0,945 | 0,954 | 0,10 |
| 16000 | 1,51 | -0,237 | 0,2240 | -19,4 | 0,950 | 0,956 | 0,11 |
| 20000 | 1,49 | -0,212 | 0,2144 | -18,5 | 0,954 | 0,958 | 0,12 |

</details>

### `espuma_pu_25` · Espuma de poliuretano 25 mm (1")

Uso: tratamiento. Confianza: **baja**. σ efectiva: una capa infinita no reproduce la subida brusca medida en sala reverberante; no es la σ de la espuma.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 25,4 mm, σ = 89759 Pa·s/m², φ = 0,950

Fondo: pared rígida.

Parámetros ajustados: sigma = 89759.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,108, máximo 0,264):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,08 | 0,24 | 0,51 | 0,74 | 0,85 | 0,90 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,96 | -81,1 | 0,9994 | -1,4 | 0,001 | 0,002 | 0,05 |
| 25 | 1,96 | -64,4 | 0,9991 | -1,8 | 0,002 | 0,004 | 0,05 |
| 31,5 | 1,96 | -51,1 | 0,9985 | -2,2 | 0,003 | 0,006 | 0,05 |
| 40 | 1,96 | -40,6 | 0,9976 | -2,8 | 0,005 | 0,009 | 0,05 |
| 50 | 1,96 | -32,3 | 0,9963 | -3,5 | 0,007 | 0,015 | 0,05 |
| 63 | 1,96 | -25,6 | 0,9941 | -4,4 | 0,012 | 0,023 | 0,05 |
| 80 | 1,95 | -20,4 | 0,9907 | -5,6 | 0,018 | 0,035 | 0,05 |
| 100 | 1,95 | -16,2 | 0,9855 | -7,0 | 0,029 | 0,053 | 0,05 |
| 125 | 1,95 | -12,9 | 0,9774 | -8,7 | 0,045 | 0,080 | 0,05 |
| 160 | 1,95 | -10,2 | 0,9650 | -10,8 | 0,069 | 0,119 | 0,05 |
| 200 | 1,95 | -8,15 | 0,9466 | -13,2 | 0,104 | 0,171 | 0,05 |
| 250 | 1,95 | -6,50 | 0,9202 | -16,1 | 0,153 | 0,239 | 0,05 |
| 315 | 1,95 | -5,19 | 0,8839 | -19,2 | 0,219 | 0,321 | 0,05 |
| 400 | 1,94 | -4,16 | 0,8369 | -22,5 | 0,300 | 0,414 | 0,05 |
| 500 | 1,94 | -3,34 | 0,7804 | -25,6 | 0,391 | 0,510 | 0,05 |
| 630 | 1,93 | -2,71 | 0,7180 | -28,3 | 0,484 | 0,601 | 0,05 |
| 800 | 1,91 | -2,21 | 0,6548 | -30,4 | 0,571 | 0,679 | 0,05 |
| 1000 | 1,89 | -1,83 | 0,5956 | -31,8 | 0,645 | 0,742 | 0,05 |
| 1250 | 1,85 | -1,54 | 0,5435 | -32,7 | 0,705 | 0,790 | 0,05 |
| 1600 | 1,81 | -1,32 | 0,4990 | -33,3 | 0,751 | 0,826 | 0,05 |
| 2000 | 1,75 | -1,15 | 0,4610 | -34,1 | 0,787 | 0,852 | 0,05 |
| 2500 | 1,68 | -1,02 | 0,4278 | -35,4 | 0,817 | 0,872 | 0,05 |
| 3150 | 1,60 | -0,915 | 0,3973 | -37,3 | 0,842 | 0,888 | 0,05 |
| 4000 | 1,51 | -0,824 | 0,3668 | -40,1 | 0,865 | 0,901 | 0,05 |
| 5000 | 1,40 | -0,730 | 0,3321 | -44,2 | 0,890 | 0,913 | 0,06 |
| 6300 | 1,31 | -0,615 | 0,2880 | -48,5 | 0,917 | 0,924 | 0,07 |
| 8000 | 1,25 | -0,490 | 0,2393 | -50,3 | 0,943 | 0,935 | 0,08 |
| 10000 | 1,24 | -0,408 | 0,2079 | -49,1 | 0,957 | 0,943 | 0,09 |
| 12500 | 1,20 | -0,352 | 0,1811 | -51,9 | 0,967 | 0,949 | 0,10 |
| 16000 | 1,18 | -0,274 | 0,1500 | -49,0 | 0,977 | 0,954 | 0,11 |
| 20000 | 1,16 | -0,231 | 0,1289 | -49,6 | 0,983 | 0,958 | 0,12 |

</details>

### `espuma_pu_13` · Espuma de poliuretano 13 mm (1/2")

Uso: tratamiento. Confianza: **baja**. σ efectiva (ver espuma de 25 mm).

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 1 mm (BRAS: mat_CR1_absorber).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 12,7 mm, σ = 1,75·10^5 Pa·s/m², φ = 0,950

Fondo: pared rígida.

Parámetros ajustados: sigma = 1,75·10^5.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,073, máximo 0,143):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,02 | 0,08 | 0,24 | 0,50 | 0,74 | 0,85 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,91 | -162 | 0,9999 | -0,7 | 0,000 | 0,001 | 0,05 |
| 25 | 1,91 | -129 | 0,9998 | -0,9 | 0,000 | 0,001 | 0,05 |
| 31,5 | 1,91 | -102 | 0,9996 | -1,1 | 0,001 | 0,002 | 0,05 |
| 40 | 1,91 | -81,2 | 0,9994 | -1,4 | 0,001 | 0,002 | 0,05 |
| 50 | 1,91 | -64,5 | 0,9991 | -1,8 | 0,002 | 0,004 | 0,05 |
| 63 | 1,91 | -51,3 | 0,9985 | -2,2 | 0,003 | 0,006 | 0,05 |
| 80 | 1,91 | -40,7 | 0,9977 | -2,8 | 0,005 | 0,009 | 0,05 |
| 100 | 1,91 | -32,4 | 0,9964 | -3,5 | 0,007 | 0,014 | 0,05 |
| 125 | 1,91 | -25,7 | 0,9943 | -4,4 | 0,011 | 0,022 | 0,05 |
| 160 | 1,91 | -20,4 | 0,9910 | -5,6 | 0,018 | 0,034 | 0,05 |
| 200 | 1,91 | -16,2 | 0,9858 | -7,0 | 0,028 | 0,052 | 0,05 |
| 250 | 1,91 | -12,9 | 0,9779 | -8,7 | 0,044 | 0,079 | 0,05 |
| 315 | 1,91 | -10,3 | 0,9658 | -10,8 | 0,067 | 0,116 | 0,05 |
| 400 | 1,91 | -8,17 | 0,9478 | -13,3 | 0,102 | 0,168 | 0,05 |
| 500 | 1,91 | -6,51 | 0,9219 | -16,1 | 0,150 | 0,235 | 0,05 |
| 630 | 1,91 | -5,20 | 0,8860 | -19,3 | 0,215 | 0,317 | 0,05 |
| 800 | 1,90 | -4,16 | 0,8392 | -22,7 | 0,296 | 0,410 | 0,05 |
| 1000 | 1,90 | -3,34 | 0,7825 | -25,9 | 0,388 | 0,506 | 0,05 |
| 1250 | 1,89 | -2,70 | 0,7194 | -28,7 | 0,482 | 0,598 | 0,05 |
| 1600 | 1,87 | -2,21 | 0,6550 | -30,9 | 0,571 | 0,678 | 0,05 |
| 2000 | 1,85 | -1,82 | 0,5942 | -32,4 | 0,647 | 0,742 | 0,05 |
| 2500 | 1,82 | -1,53 | 0,5403 | -33,3 | 0,708 | 0,792 | 0,05 |
| 3150 | 1,78 | -1,30 | 0,4943 | -34,0 | 0,756 | 0,828 | 0,05 |
| 4000 | 1,73 | -1,13 | 0,4553 | -34,6 | 0,793 | 0,855 | 0,05 |
| 5000 | 1,67 | -0,998 | 0,4217 | -35,7 | 0,822 | 0,875 | 0,06 |
| 6300 | 1,59 | -0,895 | 0,3915 | -37,4 | 0,847 | 0,890 | 0,07 |
| 8000 | 1,50 | -0,809 | 0,3621 | -40,2 | 0,869 | 0,903 | 0,08 |
| 10000 | 1,40 | -0,720 | 0,3287 | -44,2 | 0,892 | 0,914 | 0,09 |
| 12500 | 1,30 | -0,608 | 0,2851 | -48,8 | 0,919 | 0,925 | 0,10 |
| 16000 | 1,25 | -0,481 | 0,2355 | -50,7 | 0,945 | 0,936 | 0,11 |
| 20000 | 1,24 | -0,398 | 0,2042 | -49,0 | 0,958 | 0,944 | 0,12 |

</details>

### `techo_fibra_mineral_plenum` · Techo registrable de fibra mineral 15 mm con plénum de 400 mm

Uso: techo. Confianza: **media**. Espesor y plénum supuestos (montaje habitual); resistividad ajustada a la absorción publicada.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 20 mm (BRAS: mat_CR3_ceiling).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 15,0 mm, σ = 77396 Pa·s/m², φ = 0,950
2. Cámara de aire 400 mm

Fondo: pared rígida.

Parámetros ajustados: sigma = 77396.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,102, máximo 0,189):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,65 | 0,80 | 0,69 | 0,73 | 0,81 | 0,89 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 2,68 | -6,49 | 0,8985 | -15,1 | 0,193 | 0,090 | 0,05 |
| 25 | 2,68 | -5,14 | 0,8553 | -17,5 | 0,269 | 0,131 | 0,05 |
| 31,5 | 2,68 | -4,06 | 0,8018 | -19,7 | 0,357 | 0,185 | 0,05 |
| 40 | 2,68 | -3,20 | 0,7410 | -21,3 | 0,451 | 0,252 | 0,05 |
| 50 | 2,68 | -2,51 | 0,6780 | -21,9 | 0,540 | 0,330 | 0,05 |
| 63 | 2,69 | -1,95 | 0,6184 | -21,3 | 0,618 | 0,414 | 0,05 |
| 80 | 2,69 | -1,50 | 0,5672 | -19,4 | 0,678 | 0,500 | 0,05 |
| 100 | 2,70 | -1,12 | 0,5268 | -16,6 | 0,723 | 0,582 | 0,05 |
| 125 | 2,71 | -0,801 | 0,4978 | -12,9 | 0,752 | 0,656 | 0,05 |
| 160 | 2,74 | -0,512 | 0,4800 | -8,6 | 0,770 | 0,720 | 0,05 |
| 200 | 2,78 | -0,225 | 0,4736 | -3,8 | 0,776 | 0,772 | 0,05 |
| 250 | 2,87 | 0,122 | 0,4836 | 1,9 | 0,766 | 0,807 | 0,06 |
| 315 | 3,12 | 0,773 | 0,5387 | 9,4 | 0,710 | 0,817 | 0,07 |
| 400 | 9,36 | 8,12 | 0,8854 | 6,1 | 0,216 | 0,725 | 0,08 |
| 500 | 2,19 | -1,43 | 0,5325 | -26,1 | 0,716 | 0,625 | 0,09 |
| 630 | 2,68 | -0,425 | 0,4672 | -7,6 | 0,782 | 0,695 | 0,10 |
| 800 | 5,95 | 1,08 | 0,7203 | 3,5 | 0,481 | 0,716 | 0,11 |
| 1000 | 2,27 | -0,788 | 0,4443 | -18,3 | 0,803 | 0,718 | 0,12 |
| 1250 | 1,46 | -3,95 | 0,8548 | -25,3 | 0,269 | 0,754 | 0,14 |
| 1600 | 3,17 | -0,830 | 0,5466 | -9,7 | 0,701 | 0,780 | 0,15 |
| 2000 | 2,72 | -1,00 | 0,5165 | -15,2 | 0,733 | 0,807 | 0,17 |
| 2500 | 1,43 | -2,06 | 0,6604 | -37,9 | 0,564 | 0,837 | 0,19 |
| 3150 | 1,81 | -0,762 | 0,3825 | -27,9 | 0,854 | 0,862 | 0,21 |
| 4000 | 1,62 | -0,665 | 0,3369 | -32,6 | 0,886 | 0,887 | 0,24 |
| 5000 | 1,18 | -0,965 | 0,4117 | -55,6 | 0,830 | 0,907 | 0,27 |
| 6300 | 1,01 | -0,610 | 0,2904 | -72,2 | 0,916 | 0,924 | 0,30 |
| 8000 | 1,07 | -0,496 | 0,2353 | -68,9 | 0,945 | 0,937 | 0,34 |
| 10000 | 1,09 | -0,388 | 0,1871 | -66,6 | 0,965 | 0,946 | 0,38 |
| 12500 | 1,17 | -0,186 | 0,1158 | -42,5 | 0,987 | 0,951 | 0,43 |
| 16000 | 1,07 | -0,172 | 0,0886 | -64,4 | 0,992 | 0,956 | 0,48 |
| 20000 | 1,06 | -0,163 | 0,0844 | -64,2 | 0,993 | 0,960 | 0,54 |

</details>

### `placa_acustica_19_pegada` · Placa acústica de fibra 19 mm (3/4") pegada al soporte

Uso: techo. Confianza: **baja**. σ efectiva; la placa real tiene fisuras y perforaciones que dan el máximo a 500–1000 Hz.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 5 mm (BRAS: mat_RockFonSonarG).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 19,0 mm, σ = 2,35·10^5 Pa·s/m², φ = 0,950

Fondo: pared rígida.

Parámetros ajustados: sigma = 2,35·10^5.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,129, máximo 0,327):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,09 | 0,24 | 0,45 | 0,62 | 0,72 | 0,80 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 3,66 | -108 | 0,9994 | -1,1 | 0,001 | 0,003 | 0,05 |
| 25 | 3,66 | -86,1 | 0,9990 | -1,3 | 0,002 | 0,004 | 0,05 |
| 31,5 | 3,66 | -68,4 | 0,9984 | -1,7 | 0,003 | 0,006 | 0,05 |
| 40 | 3,66 | -54,3 | 0,9975 | -2,1 | 0,005 | 0,010 | 0,05 |
| 50 | 3,66 | -43,2 | 0,9961 | -2,6 | 0,008 | 0,015 | 0,05 |
| 63 | 3,66 | -34,3 | 0,9939 | -3,3 | 0,012 | 0,023 | 0,05 |
| 80 | 3,66 | -27,3 | 0,9904 | -4,1 | 0,019 | 0,036 | 0,05 |
| 100 | 3,66 | -21,7 | 0,9851 | -5,1 | 0,030 | 0,055 | 0,05 |
| 125 | 3,65 | -17,3 | 0,9770 | -6,3 | 0,046 | 0,082 | 0,05 |
| 160 | 3,65 | -13,8 | 0,9650 | -7,7 | 0,069 | 0,120 | 0,05 |
| 200 | 3,64 | -11,0 | 0,9479 | -9,3 | 0,101 | 0,170 | 0,05 |
| 250 | 3,63 | -8,87 | 0,9246 | -11,1 | 0,145 | 0,233 | 0,05 |
| 315 | 3,61 | -7,16 | 0,8949 | -12,7 | 0,199 | 0,305 | 0,05 |
| 400 | 3,58 | -5,83 | 0,8600 | -14,3 | 0,260 | 0,382 | 0,05 |
| 500 | 3,54 | -4,81 | 0,8224 | -15,5 | 0,324 | 0,457 | 0,05 |
| 630 | 3,48 | -4,03 | 0,7855 | -16,4 | 0,383 | 0,523 | 0,05 |
| 800 | 3,39 | -3,45 | 0,7517 | -17,1 | 0,435 | 0,578 | 0,05 |
| 1000 | 3,26 | -3,02 | 0,7220 | -17,9 | 0,479 | 0,622 | 0,06 |
| 1250 | 3,09 | -2,69 | 0,6956 | -18,9 | 0,516 | 0,657 | 0,07 |
| 1600 | 2,88 | -2,42 | 0,6704 | -20,2 | 0,551 | 0,688 | 0,08 |
| 2000 | 2,64 | -2,19 | 0,6440 | -22,1 | 0,585 | 0,716 | 0,09 |
| 2500 | 2,40 | -1,96 | 0,6144 | -24,5 | 0,623 | 0,745 | 0,10 |
| 3150 | 2,18 | -1,74 | 0,5802 | -27,2 | 0,663 | 0,774 | 0,11 |
| 4000 | 1,98 | -1,53 | 0,5417 | -30,2 | 0,707 | 0,803 | 0,12 |
| 5000 | 1,82 | -1,32 | 0,5000 | -33,1 | 0,750 | 0,831 | 0,14 |
| 6300 | 1,68 | -1,14 | 0,4569 | -36,0 | 0,791 | 0,856 | 0,15 |
| 8000 | 1,57 | -0,986 | 0,4138 | -38,9 | 0,829 | 0,878 | 0,17 |
| 10000 | 1,48 | -0,848 | 0,3716 | -41,6 | 0,862 | 0,896 | 0,19 |
| 12500 | 1,40 | -0,725 | 0,3302 | -44,4 | 0,891 | 0,911 | 0,21 |
| 16000 | 1,33 | -0,614 | 0,2895 | -46,9 | 0,916 | 0,923 | 0,24 |
| 20000 | 1,28 | -0,516 | 0,2509 | -49,0 | 0,937 | 0,934 | 0,27 |

</details>

### `microperforado_05_1pc_c50` · Microperforado: orificios 0,5 mm, 1 %, chapa 0,5 mm, cámara 50 mm

Uso: tratamiento. Confianza: **media**. Diseño: parámetros de un MPP típico, sin ajuste.

Clase de fase: `diseno` (sin medida). Profundidad característica: 1 mm (BRAS: mat_CR3_stagePanels).

Construcción, desde la sala:

1. Placa perforada: espesor 0,5 mm, orificios Ø 0,5 mm, perforación 1,0 %
2. Cámara de aire 50 mm particionada (reacción local)

Fondo: pared rígida.

Fuentes: D.-Y. Maa, "Potential of microperforated panel absorber", J. Acoust. Soc. Am. 104(5), 2861–2866 (1998).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,292 | -54,7 | 0,9998 | -2,1 | 0,000 | 0,001 | 0,05 |
| 25 | 0,294 | -43,4 | 0,9997 | -2,6 | 0,001 | 0,001 | 0,05 |
| 31,5 | 0,296 | -34,5 | 0,9995 | -3,3 | 0,001 | 0,002 | 0,05 |
| 40 | 0,298 | -27,4 | 0,9992 | -4,2 | 0,002 | 0,003 | 0,05 |
| 50 | 0,301 | -21,7 | 0,9987 | -5,3 | 0,003 | 0,005 | 0,05 |
| 63 | 0,304 | -17,2 | 0,9980 | -6,7 | 0,004 | 0,008 | 0,05 |
| 80 | 0,308 | -13,6 | 0,9967 | -8,4 | 0,007 | 0,012 | 0,05 |
| 100 | 0,312 | -10,7 | 0,9946 | -10,7 | 0,011 | 0,019 | 0,05 |
| 125 | 0,317 | -8,41 | 0,9912 | -13,6 | 0,018 | 0,030 | 0,05 |
| 160 | 0,324 | -6,55 | 0,9854 | -17,3 | 0,029 | 0,046 | 0,05 |
| 200 | 0,331 | -5,05 | 0,9754 | -22,3 | 0,049 | 0,073 | 0,05 |
| 250 | 0,340 | -3,81 | 0,9574 | -29,2 | 0,083 | 0,116 | 0,05 |
| 315 | 0,351 | -2,78 | 0,9236 | -39,1 | 0,147 | 0,184 | 0,05 |
| 400 | 0,363 | -1,90 | 0,8565 | -54,3 | 0,266 | 0,292 | 0,05 |
| 500 | 0,378 | -1,12 | 0,7206 | -80,1 | 0,481 | 0,444 | 0,05 |
| 630 | 0,396 | -0,399 | 0,4986 | -130,6 | 0,751 | 0,596 | 0,05 |
| 800 | 0,417 | 0,296 | 0,4517 | 141,3 | 0,796 | 0,627 | 0,05 |
| 1000 | 0,442 | 1,01 | 0,6543 | 84,1 | 0,572 | 0,518 | 0,05 |
| 1250 | 0,471 | 1,77 | 0,8031 | 56,3 | 0,355 | 0,379 | 0,05 |
| 1600 | 0,505 | 2,65 | 0,8845 | 40,2 | 0,218 | 0,266 | 0,05 |
| 2000 | 0,545 | 3,72 | 0,9305 | 29,5 | 0,134 | 0,183 | 0,05 |
| 2500 | 0,591 | 5,22 | 0,9594 | 21,4 | 0,079 | 0,118 | 0,05 |
| 3150 | 0,644 | 9,37 | 0,9857 | 12,1 | 0,028 | 0,081 | 0,05 |
| 4000 | 0,705 | 4,93 | 0,9469 | 22,5 | 0,103 | 0,194 | 0,05 |
| 5000 | 0,775 | 8,32 | 0,9784 | 13,6 | 0,043 | 0,072 | 0,06 |
| 6300 | 0,855 | 12,4 | 0,9890 | 9,2 | 0,022 | 0,047 | 0,07 |
| 8000 | 0,946 | 12,6 | 0,9882 | 9,0 | 0,023 | 0,052 | 0,08 |
| 10000 | 1,05 | 20,2 | 0,9949 | 5,7 | 0,010 | 0,046 | 0,09 |
| 12500 | 1,17 | 21,3 | 0,9949 | 5,3 | 0,010 | 0,019 | 0,10 |
| 16000 | 1,30 | 26,4 | 0,9963 | 4,3 | 0,007 | 0,014 | 0,11 |
| 20000 | 1,45 | 34,1 | 0,9975 | 3,4 | 0,005 | 0,011 | 0,12 |

</details>

### `microperforado_05_1pc_c100` · Microperforado: orificios 0,5 mm, 1 %, chapa 0,5 mm, cámara 100 mm

Uso: tratamiento. Confianza: **media**.

Clase de fase: `diseno` (sin medida). Profundidad característica: 1 mm (BRAS: mat_CR3_stagePanels).

Construcción, desde la sala:

1. Placa perforada: espesor 0,5 mm, orificios Ø 0,5 mm, perforación 1,0 %
2. Cámara de aire 100 mm particionada (reacción local)

Fondo: pared rígida.

Fuentes: D.-Y. Maa, "Potential of microperforated panel absorber", J. Acoust. Soc. Am. 104(5), 2861–2866 (1998).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,292 | -27,3 | 0,9992 | -4,2 | 0,002 | 0,003 | 0,05 |
| 25 | 0,294 | -21,7 | 0,9988 | -5,3 | 0,002 | 0,005 | 0,05 |
| 31,5 | 0,296 | -17,2 | 0,9980 | -6,7 | 0,004 | 0,007 | 0,05 |
| 40 | 0,298 | -13,6 | 0,9968 | -8,4 | 0,006 | 0,011 | 0,05 |
| 50 | 0,301 | -10,8 | 0,9949 | -10,6 | 0,010 | 0,018 | 0,05 |
| 63 | 0,304 | -8,50 | 0,9917 | -13,4 | 0,016 | 0,028 | 0,05 |
| 80 | 0,308 | -6,68 | 0,9866 | -17,0 | 0,027 | 0,043 | 0,05 |
| 100 | 0,312 | -5,21 | 0,9782 | -21,6 | 0,043 | 0,066 | 0,05 |
| 125 | 0,317 | -4,03 | 0,9640 | -27,7 | 0,071 | 0,100 | 0,05 |
| 160 | 0,324 | -3,06 | 0,9398 | -35,9 | 0,117 | 0,151 | 0,05 |
| 200 | 0,331 | -2,25 | 0,8976 | -47,2 | 0,194 | 0,225 | 0,05 |
| 250 | 0,340 | -1,56 | 0,8232 | -63,7 | 0,322 | 0,328 | 0,05 |
| 315 | 0,351 | -0,951 | 0,6971 | -89,2 | 0,514 | 0,455 | 0,05 |
| 400 | 0,363 | -0,395 | 0,5279 | -132,1 | 0,721 | 0,569 | 0,05 |
| 500 | 0,378 | 0,143 | 0,4605 | 161,2 | 0,788 | 0,608 | 0,05 |
| 630 | 0,396 | 0,694 | 0,5903 | 104,6 | 0,652 | 0,548 | 0,05 |
| 800 | 0,417 | 1,30 | 0,7415 | 71,5 | 0,450 | 0,434 | 0,05 |
| 1000 | 0,442 | 2,04 | 0,8467 | 50,5 | 0,283 | 0,315 | 0,05 |
| 1250 | 0,471 | 3,12 | 0,9174 | 34,9 | 0,158 | 0,202 | 0,05 |
| 1600 | 0,505 | 6,85 | 0,9793 | 16,5 | 0,041 | 0,079 | 0,05 |
| 2000 | 0,545 | 1,68 | 0,7622 | 57,8 | 0,419 | 0,374 | 0,05 |
| 2500 | 0,591 | 4,21 | 0,9398 | 26,3 | 0,117 | 0,169 | 0,05 |
| 3150 | 0,644 | 7,26 | 0,9765 | 15,6 | 0,046 | 0,142 | 0,05 |
| 4000 | 0,705 | 6,12 | 0,9644 | 18,3 | 0,070 | 0,179 | 0,05 |
| 5000 | 0,775 | 12,4 | 0,9900 | 9,2 | 0,020 | 0,177 | 0,06 |
| 6300 | 0,855 | 11,2 | 0,9866 | 10,2 | 0,027 | 0,049 | 0,07 |
| 8000 | 0,946 | 13,7 | 0,9900 | 8,3 | 0,020 | 0,036 | 0,08 |
| 10000 | 1,05 | 18,2 | 0,9937 | 6,3 | 0,012 | 0,032 | 0,09 |
| 12500 | 1,17 | 20,2 | 0,9943 | 5,7 | 0,011 | 0,021 | 0,10 |
| 16000 | 1,30 | 24,9 | 0,9958 | 4,6 | 0,008 | 0,013 | 0,11 |
| 20000 | 1,45 | 33,0 | 0,9974 | 3,5 | 0,005 | 0,011 | 0,12 |

</details>

### `yeso_perforado_8_15pc` · Placa de yeso perforada 12,5 mm (Ø 8 mm, 15 %) + 50 mm lana + plénum 200 mm

Uso: techo. Confianza: **media**. Diseño: montaje de techo continuo perforado.

Clase de fase: `diseno` (sin medida). Profundidad característica: 2 mm (BRAS: mat_CR4_whitePanels).

Construcción, desde la sala:

1. Placa perforada: espesor 12,5 mm, orificios Ø 8,0 mm, perforación 15,0 %
2. Poroso (Miki): 50,0 mm, σ = 10300 Pa·s/m²
3. Cámara de aire 150 mm

Fondo: pared rígida.

Fuentes: D.-Y. Maa, "Potential of microperforated panel absorber", J. Acoust. Soc. Am. 104(5), 2861–2866 (1998).; Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,967 | -12,7 | 0,9882 | -9,0 | 0,023 | 0,016 | 0,05 |
| 25 | 0,945 | -10,1 | 0,9819 | -11,2 | 0,036 | 0,025 | 0,05 |
| 31,5 | 0,925 | -7,98 | 0,9721 | -14,1 | 0,055 | 0,039 | 0,05 |
| 40 | 0,908 | -6,30 | 0,9572 | -17,7 | 0,084 | 0,059 | 0,05 |
| 50 | 0,893 | -4,95 | 0,9342 | -22,2 | 0,127 | 0,090 | 0,05 |
| 63 | 0,882 | -3,86 | 0,8991 | -27,8 | 0,192 | 0,134 | 0,05 |
| 80 | 0,875 | -2,96 | 0,8459 | -34,7 | 0,284 | 0,198 | 0,05 |
| 100 | 0,873 | -2,23 | 0,7665 | -43,3 | 0,413 | 0,287 | 0,05 |
| 125 | 0,879 | -1,61 | 0,6517 | -53,8 | 0,575 | 0,402 | 0,05 |
| 160 | 0,893 | -1,07 | 0,4947 | -66,2 | 0,755 | 0,540 | 0,05 |
| 200 | 0,919 | -0,591 | 0,2973 | -80,7 | 0,912 | 0,682 | 0,05 |
| 250 | 0,962 | -0,144 | 0,0756 | -100,4 | 0,994 | 0,800 | 0,05 |
| 315 | 1,04 | 0,296 | 0,1449 | 74,8 | 0,979 | 0,863 | 0,05 |
| 400 | 1,17 | 0,755 | 0,3370 | 58,4 | 0,886 | 0,861 | 0,05 |
| 500 | 1,42 | 1,26 | 0,4867 | 43,9 | 0,763 | 0,809 | 0,05 |
| 630 | 2,08 | 1,77 | 0,5832 | 28,7 | 0,660 | 0,738 | 0,05 |
| 800 | 3,52 | 0,381 | 0,5619 | 3,8 | 0,684 | 0,711 | 0,05 |
| 1000 | 0,639 | 0,768 | 0,4687 | 90,0 | 0,780 | 0,770 | 0,05 |
| 1250 | 1,06 | 2,44 | 0,7645 | 38,8 | 0,416 | 0,624 | 0,05 |
| 1600 | 1,80 | 2,39 | 0,6840 | 31,0 | 0,532 | 0,493 | 0,05 |
| 2000 | 0,740 | 3,58 | 0,9016 | 30,1 | 0,187 | 0,383 | 0,05 |
| 2500 | 1,33 | 4,23 | 0,8782 | 24,4 | 0,229 | 0,280 | 0,06 |
| 3150 | 1,54 | 6,18 | 0,9285 | 17,4 | 0,138 | 0,205 | 0,07 |
| 4000 | 1,41 | 7,65 | 0,9551 | 14,4 | 0,088 | 0,147 | 0,08 |
| 5000 | 1,33 | 9,27 | 0,9706 | 12,1 | 0,058 | 0,101 | 0,09 |
| 6300 | 1,06 | 12,1 | 0,9858 | 9,4 | 0,028 | 0,068 | 0,10 |
| 8000 | 1,04 | 15,1 | 0,9910 | 7,5 | 0,018 | 0,046 | 0,11 |
| 10000 | 1,29 | 19,0 | 0,9929 | 6,0 | 0,014 | 0,031 | 0,12 |
| 12500 | 1,25 | 24,0 | 0,9957 | 4,8 | 0,009 | 0,021 | 0,14 |
| 16000 | 1,22 | 30,3 | 0,9974 | 3,8 | 0,005 | 0,014 | 0,15 |
| 20000 | 1,17 | 38,1 | 0,9984 | 3,0 | 0,003 | 0,009 | 0,17 |

</details>

### `madera_perforada_16_6pc` · Tablero perforado 16 mm (Ø 8 mm, 6 %) + 50 mm lana + 50 mm aire

Uso: tratamiento. Confianza: **media**. Resonador de Helmholtz de banda media-grave.

Clase de fase: `diseno` (sin medida). Profundidad característica: 2 mm (BRAS: mat_MDF12mm_plane).

Construcción, desde la sala:

1. Placa perforada: espesor 16,0 mm, orificios Ø 8,0 mm, perforación 6,0 %
2. Poroso (Miki): 50,0 mm, σ = 10300 Pa·s/m²
3. Cámara de aire 50 mm particionada (reacción local)

Fondo: pared rígida.

Fuentes: D.-Y. Maa, "Potential of microperforated panel absorber", J. Acoust. Soc. Am. 104(5), 2861–2866 (1998).; Resistividad al flujo declarada por fabricantes: lana de roca Knauf KR S/SK/L/M (32–60 kg/m³: 9,5–14,3 kPa·s/m²) y lana de vidrio Bradford (14 kg/m³: 5,8 kPa·s/m²; 18 kg/m³: 8,0 kPa·s/m²), recopiladas por J. Schulz, jochenschulz.me.; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,865 | -23,2 | 0,9968 | -4,9 | 0,006 | 0,013 | 0,05 |
| 25 | 0,859 | -18,4 | 0,9950 | -6,2 | 0,010 | 0,020 | 0,05 |
| 31,5 | 0,848 | -14,6 | 0,9921 | -7,8 | 0,016 | 0,031 | 0,05 |
| 40 | 0,834 | -11,5 | 0,9876 | -9,9 | 0,025 | 0,048 | 0,05 |
| 50 | 0,819 | -9,00 | 0,9804 | -12,6 | 0,039 | 0,072 | 0,05 |
| 63 | 0,804 | -6,99 | 0,9687 | -16,1 | 0,062 | 0,109 | 0,05 |
| 80 | 0,791 | -5,36 | 0,9491 | -20,7 | 0,099 | 0,164 | 0,05 |
| 100 | 0,780 | -4,00 | 0,9149 | -27,2 | 0,163 | 0,247 | 0,05 |
| 125 | 0,773 | -2,85 | 0,8516 | -36,5 | 0,275 | 0,370 | 0,05 |
| 160 | 0,771 | -1,85 | 0,7273 | -50,9 | 0,471 | 0,544 | 0,05 |
| 200 | 0,775 | -0,940 | 0,4815 | -75,6 | 0,768 | 0,748 | 0,05 |
| 250 | 0,787 | -0,0842 | 0,1279 | -155,7 | 0,984 | 0,868 | 0,05 |
| 315 | 0,811 | 0,766 | 0,4013 | 80,9 | 0,839 | 0,793 | 0,05 |
| 400 | 0,852 | 1,65 | 0,6690 | 53,3 | 0,552 | 0,607 | 0,05 |
| 500 | 0,917 | 2,63 | 0,8080 | 37,9 | 0,347 | 0,435 | 0,05 |
| 630 | 1,03 | 3,72 | 0,8785 | 28,1 | 0,228 | 0,313 | 0,05 |
| 800 | 1,21 | 4,99 | 0,9152 | 21,5 | 0,162 | 0,235 | 0,05 |
| 1000 | 1,55 | 6,42 | 0,9330 | 16,8 | 0,130 | 0,189 | 0,05 |
| 1250 | 2,02 | 7,77 | 0,9401 | 13,8 | 0,116 | 0,164 | 0,05 |
| 1600 | 1,71 | 9,06 | 0,9610 | 12,2 | 0,076 | 0,130 | 0,05 |
| 2000 | 0,958 | 11,9 | 0,9868 | 9,5 | 0,026 | 0,073 | 0,05 |
| 2500 | 1,04 | 15,8 | 0,9918 | 7,2 | 0,016 | 0,039 | 0,06 |
| 3150 | 1,71 | 19,4 | 0,9910 | 5,9 | 0,018 | 0,029 | 0,07 |
| 4000 | 1,13 | 24,9 | 0,9964 | 4,6 | 0,007 | 0,019 | 0,08 |
| 5000 | 1,38 | 31,0 | 0,9971 | 3,7 | 0,006 | 0,013 | 0,09 |
| 6300 | 1,55 | 39,4 | 0,9980 | 2,9 | 0,004 | 0,008 | 0,10 |
| 8000 | 1,48 | 49,6 | 0,9988 | 2,3 | 0,002 | 0,005 | 0,11 |
| 10000 | 1,43 | 62,3 | 0,9993 | 1,8 | 0,001 | 0,004 | 0,12 |
| 12500 | 1,37 | 78,6 | 0,9996 | 1,5 | 0,001 | 0,002 | 0,14 |
| 16000 | 1,39 | 98,9 | 0,9997 | 1,2 | 0,001 | 0,002 | 0,15 |
| 20000 | 1,52 | 124 | 0,9998 | 0,9 | 0,000 | 0,001 | 0,17 |

</details>

### `resonador_membrana_4mm_c100` · Resonador de membrana: contrachapado 4 mm, cámara 100 mm con 50 mm de lana

Uso: tratamiento. Confianza: **media**. Diseño: masa 2,4 kg/m², resonancia en torno a 120 Hz; pérdidas del panel supuestas (20 Pa·s/m).

Clase de fase: `diseno` (sin medida). Profundidad característica: 2 mm (BRAS: mat_MDF12mm_plane).

Construcción, desde la sala:

1. Lámina: masa 2,40 kg/m², r = 20,0 Pa·s/m
2. Cámara de aire 50 mm particionada (reacción local)
3. Poroso (Miki): 50,0 mm, σ = 10300 Pa·s/m²

Fondo: pared rígida.

Fuentes: Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,360 | -22,5 | 0,9986 | -5,1 | 0,003 | 0,007 | 0,05 |
| 25 | 0,368 | -17,6 | 0,9976 | -6,5 | 0,005 | 0,011 | 0,05 |
| 31,5 | 0,368 | -13,5 | 0,9960 | -8,4 | 0,008 | 0,018 | 0,05 |
| 40 | 0,362 | -10,2 | 0,9932 | -11,2 | 0,014 | 0,030 | 0,05 |
| 50 | 0,353 | -7,45 | 0,9876 | -15,3 | 0,025 | 0,051 | 0,05 |
| 63 | 0,341 | -5,07 | 0,9749 | -22,2 | 0,050 | 0,096 | 0,05 |
| 80 | 0,328 | -2,96 | 0,9355 | -37,0 | 0,125 | 0,205 | 0,05 |
| 100 | 0,314 | -0,994 | 0,7332 | -87,5 | 0,462 | 0,475 | 0,05 |
| 125 | 0,300 | 0,921 | 0,7259 | 91,9 | 0,473 | 0,477 | 0,05 |
| 160 | 0,288 | 2,89 | 0,9408 | 37,8 | 0,115 | 0,196 | 0,05 |
| 200 | 0,277 | 5,02 | 0,9791 | 22,5 | 0,041 | 0,085 | 0,05 |
| 250 | 0,270 | 7,42 | 0,9904 | 15,3 | 0,019 | 0,043 | 0,05 |
| 315 | 0,267 | 10,2 | 0,9950 | 11,2 | 0,010 | 0,024 | 0,05 |
| 400 | 0,271 | 13,6 | 0,9971 | 8,4 | 0,006 | 0,014 | 0,05 |
| 500 | 0,286 | 17,7 | 0,9982 | 6,5 | 0,004 | 0,009 | 0,05 |
| 630 | 0,321 | 22,7 | 0,9988 | 5,0 | 0,002 | 0,006 | 0,05 |
| 800 | 0,400 | 28,9 | 0,9990 | 4,0 | 0,002 | 0,004 | 0,05 |
| 1000 | 0,579 | 36,7 | 0,9991 | 3,1 | 0,002 | 0,003 | 0,05 |
| 1250 | 0,961 | 46,3 | 0,9991 | 2,5 | 0,002 | 0,003 | 0,05 |
| 1600 | 1,14 | 57,8 | 0,9993 | 2,0 | 0,001 | 0,002 | 0,05 |
| 2000 | 0,812 | 72,8 | 0,9997 | 1,6 | 0,001 | 0,001 | 0,05 |
| 2500 | 0,937 | 92,1 | 0,9998 | 1,2 | 0,000 | 0,001 | 0,06 |
| 3150 | 1,70 | 115 | 0,9997 | 1,0 | 0,001 | 0,001 | 0,07 |
| 4000 | 0,774 | 145 | 0,9999 | 0,8 | 0,000 | 0,000 | 0,08 |
| 5000 | 0,996 | 183 | 0,9999 | 0,6 | 0,000 | 0,000 | 0,09 |
| 6300 | 1,43 | 230 | 0,9999 | 0,5 | 0,000 | 0,000 | 0,10 |
| 8000 | 1,02 | 290 | 1,0000 | 0,4 | 0,000 | 0,000 | 0,11 |
| 10000 | 1,23 | 365 | 1,0000 | 0,3 | 0,000 | 0,000 | 0,12 |
| 12500 | 1,05 | 460 | 1,0000 | 0,2 | 0,000 | 0,000 | 0,14 |
| 16000 | 1,01 | 578 | 1,0000 | 0,2 | 0,000 | 0,000 | 0,15 |
| 20000 | 1,18 | 728 | 1,0000 | 0,2 | 0,000 | 0,000 | 0,17 |

</details>

### `contrachapado_3mm_c75_lana` · Contrachapado 3–4 mm sobre cámara de 75 mm con lana mineral

Uso: tratamiento. Confianza: **media**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 2 mm (BRAS: mat_MDF12mm_plane).

Construcción, desde la sala:

1. Lámina: masa 2,10 kg/m², r = 4,40 Pa·s/m
2. Poroso (Miki): 75,0 mm, σ = 10300 Pa·s/m²

Fondo: pared rígida.
En paralelo (absorción propia de la superficie): Poroso efectivo (JCA simple): 5,0 mm, σ = 3,93·10^7 Pa·s/m², φ = 0,186 sobre pared rígida.

Parámetros ajustados: r = 4,40, sigma_s = 3,93·10^7, phi_s = 0,186.

Fuentes: Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik).; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

Contraste con la α publicada de Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik). (ajuste; error medio 0,051, máximo 0,144):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,64 | 0,21 | 0,06 | 0,05 | 0,06 | 0,07 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,991 | -26,1 | 0,9971 | -4,4 | 0,006 | 0,013 | 0,05 |
| 25 | 0,996 | -20,5 | 0,9953 | -5,6 | 0,009 | 0,021 | 0,05 |
| 31,5 | 0,987 | -15,9 | 0,9923 | -7,2 | 0,015 | 0,033 | 0,05 |
| 40 | 0,970 | -12,2 | 0,9872 | -9,3 | 0,025 | 0,053 | 0,05 |
| 50 | 0,946 | -9,14 | 0,9781 | -12,4 | 0,043 | 0,087 | 0,05 |
| 63 | 0,918 | -6,55 | 0,9598 | -17,0 | 0,079 | 0,148 | 0,05 |
| 80 | 0,889 | -4,30 | 0,9157 | -25,2 | 0,161 | 0,270 | 0,05 |
| 100 | 0,861 | -2,25 | 0,7727 | -43,1 | 0,403 | 0,531 | 0,05 |
| 125 | 0,838 | -0,313 | 0,1892 | -107,7 | 0,964 | 0,853 | 0,05 |
| 160 | 0,828 | 1,64 | 0,6706 | 54,2 | 0,550 | 0,644 | 0,05 |
| 200 | 0,844 | 3,70 | 0,8960 | 28,9 | 0,197 | 0,320 | 0,05 |
| 250 | 0,910 | 6,01 | 0,9532 | 18,5 | 0,091 | 0,171 | 0,05 |
| 315 | 1,06 | 8,69 | 0,9731 | 12,9 | 0,053 | 0,105 | 0,05 |
| 400 | 1,36 | 11,9 | 0,9814 | 9,5 | 0,037 | 0,074 | 0,05 |
| 500 | 1,91 | 15,9 | 0,9853 | 7,1 | 0,029 | 0,058 | 0,05 |
| 630 | 2,91 | 20,9 | 0,9870 | 5,4 | 0,026 | 0,050 | 0,05 |
| 800 | 4,78 | 27,4 | 0,9877 | 4,1 | 0,024 | 0,047 | 0,05 |
| 1000 | 8,40 | 35,8 | 0,9876 | 3,0 | 0,025 | 0,046 | 0,05 |
| 1250 | 15,6 | 46,4 | 0,9871 | 2,2 | 0,026 | 0,048 | 0,05 |
| 1600 | 29,7 | 58,5 | 0,9863 | 1,6 | 0,027 | 0,051 | 0,05 |
| 2000 | 56,2 | 66,7 | 0,9853 | 1,0 | 0,029 | 0,056 | 0,05 |
| 2500 | 93,3 | 52,9 | 0,9839 | 0,5 | 0,032 | 0,061 | 0,06 |
| 3150 | 109 | 12,4 | 0,9821 | 0,1 | 0,036 | 0,067 | 0,07 |
| 4000 | 94,9 | -19,4 | 0,9800 | -0,2 | 0,040 | 0,074 | 0,08 |
| 5000 | 74,4 | -32,2 | 0,9776 | -0,6 | 0,044 | 0,083 | 0,09 |
| 6300 | 58,3 | -34,6 | 0,9749 | -0,9 | 0,050 | 0,092 | 0,10 |
| 8000 | 46,9 | -33,0 | 0,9719 | -1,2 | 0,055 | 0,102 | 0,11 |
| 10000 | 38,7 | -30,3 | 0,9685 | -1,4 | 0,062 | 0,113 | 0,12 |
| 12500 | 32,7 | -27,3 | 0,9646 | -1,7 | 0,070 | 0,126 | 0,14 |
| 16000 | 28,1 | -24,4 | 0,9603 | -2,0 | 0,078 | 0,139 | 0,15 |
| 20000 | 24,4 | -21,8 | 0,9554 | -2,3 | 0,087 | 0,155 | 0,17 |

</details>

## Construcción y acabados

### `cortina_pesada_plisada` · Cortina pesada de terciopelo (610 g/m², plisada al 50 %) a 100 mm de la pared

Uso: pared. Confianza: **media**. Masa por superficie proyectada (doble tela por el plisado); separación supuesta.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 50 mm (asignada: pliegues de unos 5 cm).

Construcción, desde la sala:

1. Tela flexible porosa: masa 1,22 kg/m², resistencia 562 Pa·s/m
2. Cámara de aire 100 mm

Fondo: pared rígida.

Parámetros ajustados: R = 562.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,052, máximo 0,098):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,10 | 0,32 | 0,62 | 0,82 | 0,64 | 0,63 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,0937 | -27,0 | 0,9997 | -4,2 | 0,001 | 0,000 | 0,05 |
| 25 | 0,143 | -21,3 | 0,9994 | -5,4 | 0,001 | 0,001 | 0,05 |
| 31,5 | 0,213 | -16,8 | 0,9985 | -6,8 | 0,003 | 0,001 | 0,05 |
| 40 | 0,310 | -13,1 | 0,9964 | -8,7 | 0,007 | 0,003 | 0,05 |
| 50 | 0,433 | -10,2 | 0,9919 | -11,1 | 0,016 | 0,007 | 0,05 |
| 63 | 0,579 | -7,95 | 0,9822 | -14,3 | 0,035 | 0,014 | 0,05 |
| 80 | 0,734 | -6,15 | 0,9634 | -18,2 | 0,072 | 0,028 | 0,05 |
| 100 | 0,885 | -4,75 | 0,9298 | -23,0 | 0,135 | 0,054 | 0,06 |
| 125 | 1,02 | -3,67 | 0,8765 | -28,5 | 0,232 | 0,094 | 0,07 |
| 160 | 1,12 | -2,83 | 0,8010 | -34,4 | 0,358 | 0,152 | 0,08 |
| 200 | 1,20 | -2,17 | 0,7061 | -40,1 | 0,501 | 0,228 | 0,09 |
| 250 | 1,25 | -1,65 | 0,5983 | -45,0 | 0,642 | 0,319 | 0,10 |
| 315 | 1,29 | -1,23 | 0,4862 | -48,4 | 0,764 | 0,420 | 0,11 |
| 400 | 1,32 | -0,878 | 0,3766 | -49,4 | 0,858 | 0,522 | 0,12 |
| 500 | 1,33 | -0,570 | 0,2749 | -46,0 | 0,924 | 0,621 | 0,14 |
| 630 | 1,34 | -0,285 | 0,1889 | -32,8 | 0,964 | 0,710 | 0,15 |
| 800 | 1,35 | 0,00745 | 0,1487 | 1,0 | 0,978 | 0,785 | 0,17 |
| 1000 | 1,35 | 0,365 | 0,2134 | 37,1 | 0,954 | 0,837 | 0,19 |
| 1250 | 1,36 | 0,981 | 0,4089 | 47,4 | 0,833 | 0,844 | 0,21 |
| 1600 | 1,36 | 4,15 | 0,8725 | 24,7 | 0,239 | 0,715 | 0,24 |
| 2000 | 1,36 | -1,73 | 0,6047 | -42,0 | 0,634 | 0,538 | 0,27 |
| 2500 | 1,36 | -0,0747 | 0,1556 | -9,9 | 0,976 | 0,619 | 0,30 |
| 3150 | 1,36 | 1,89 | 0,6360 | 40,5 | 0,596 | 0,662 | 0,34 |
| 4000 | 1,36 | -0,610 | 0,2906 | -44,9 | 0,916 | 0,594 | 0,38 |
| 5000 | 1,36 | 3,94 | 0,8616 | 25,7 | 0,258 | 0,628 | 0,43 |
| 6300 | 1,36 | 0,636 | 0,2991 | 45,4 | 0,911 | 0,620 | 0,48 |
| 8000 | 1,36 | 0,441 | 0,2371 | 40,1 | 0,944 | 0,615 | 0,54 |
| 10000 | 1,36 | 1,67 | 0,5904 | 42,6 | 0,651 | 0,616 | 0,60 |
| 12500 | 1,36 | -0,558 | 0,2739 | -43,8 | 0,925 | 0,619 | 0,68 |
| 16000 | 1,36 | -1,09 | 0,4412 | -46,9 | 0,805 | 0,619 | 0,76 |
| 20000 | 1,36 | 0,426 | 0,2328 | 39,5 | 0,946 | 0,621 | 0,85 |

</details>

### `cortina_media_plisada` · Cortina media de terciopelo (475 g/m², plisada al 50 %) a 100 mm de la pared

Uso: pared. Confianza: **media**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 50 mm (asignada: pliegues de unos 5 cm).

Construcción, desde la sala:

1. Tela flexible porosa: masa 0,950 kg/m², resistencia 453 Pa·s/m
2. Cámara de aire 100 mm

Fondo: pared rígida.

Parámetros ajustados: R = 453.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,046, máximo 0,101):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,08 | 0,28 | 0,58 | 0,79 | 0,60 | 0,60 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,0708 | -27,1 | 0,9998 | -4,2 | 0,000 | 0,000 | 0,05 |
| 25 | 0,108 | -21,4 | 0,9995 | -5,3 | 0,001 | 0,000 | 0,05 |
| 31,5 | 0,162 | -16,9 | 0,9989 | -6,8 | 0,002 | 0,001 | 0,05 |
| 40 | 0,236 | -13,2 | 0,9973 | -8,6 | 0,005 | 0,002 | 0,05 |
| 50 | 0,333 | -10,4 | 0,9939 | -11,0 | 0,012 | 0,005 | 0,05 |
| 63 | 0,448 | -8,08 | 0,9866 | -14,1 | 0,027 | 0,011 | 0,05 |
| 80 | 0,573 | -6,28 | 0,9723 | -18,0 | 0,055 | 0,022 | 0,05 |
| 100 | 0,696 | -4,87 | 0,9463 | -22,8 | 0,105 | 0,042 | 0,06 |
| 125 | 0,804 | -3,78 | 0,9035 | -28,5 | 0,184 | 0,074 | 0,07 |
| 160 | 0,892 | -2,92 | 0,8399 | -35,0 | 0,294 | 0,123 | 0,08 |
| 200 | 0,958 | -2,25 | 0,7545 | -42,1 | 0,431 | 0,190 | 0,09 |
| 250 | 1,01 | -1,72 | 0,6501 | -49,3 | 0,577 | 0,274 | 0,10 |
| 315 | 1,04 | -1,28 | 0,5325 | -56,2 | 0,716 | 0,372 | 0,11 |
| 400 | 1,06 | -0,918 | 0,4082 | -62,3 | 0,833 | 0,477 | 0,12 |
| 500 | 1,07 | -0,603 | 0,2813 | -66,9 | 0,921 | 0,581 | 0,14 |
| 630 | 1,08 | -0,311 | 0,1529 | -66,9 | 0,977 | 0,677 | 0,15 |
| 800 | 1,09 | -0,0132 | 0,0422 | -8,3 | 0,998 | 0,759 | 0,17 |
| 1000 | 1,09 | 0,349 | 0,1700 | 66,0 | 0,971 | 0,814 | 0,19 |
| 1250 | 1,09 | 0,968 | 0,4217 | 59,7 | 0,822 | 0,816 | 0,21 |
| 1600 | 1,09 | 4,14 | 0,8924 | 25,5 | 0,204 | 0,675 | 0,24 |
| 2000 | 1,10 | -1,74 | 0,6401 | -47,1 | 0,590 | 0,495 | 0,27 |
| 2500 | 1,10 | -0,0813 | 0,0600 | -38,0 | 0,996 | 0,583 | 0,30 |
| 3150 | 1,10 | 1,88 | 0,6691 | 45,1 | 0,552 | 0,630 | 0,34 |
| 4000 | 1,10 | -0,614 | 0,2846 | -64,7 | 0,919 | 0,559 | 0,38 |
| 5000 | 1,10 | 3,94 | 0,8830 | 26,6 | 0,220 | 0,595 | 0,43 |
| 6300 | 1,10 | 0,634 | 0,2926 | 64,5 | 0,914 | 0,587 | 0,48 |
| 8000 | 1,10 | 0,439 | 0,2097 | 65,7 | 0,956 | 0,581 | 0,54 |
| 10000 | 1,10 | 1,67 | 0,6232 | 48,2 | 0,612 | 0,583 | 0,60 |
| 12500 | 1,10 | -0,559 | 0,2615 | -65,2 | 0,932 | 0,587 | 0,68 |
| 16000 | 1,10 | -1,09 | 0,4629 | -57,5 | 0,786 | 0,586 | 0,76 |
| 20000 | 1,10 | 0,425 | 0,2039 | 65,7 | 0,958 | 0,587 | 0,85 |

</details>

### `cortina_ligera_lisa` · Cortina ligera de muletón (340 g/m²) lisa

Uso: pared. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 5 mm (asignada: tela lisa).

Construcción, desde la sala:

1. Tela flexible porosa: masa 0,340 kg/m², resistencia 98,4 Pa·s/m
2. Cámara de aire 32 mm

Fondo: pared rígida.

Parámetros ajustados: R = 98,4, d = 0,0319.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,041, máximo 0,076):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,00 | 0,01 | 0,03 | 0,12 | 0,29 | 0,34 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0,0376 | -85,9 | 1,0000 | -1,3 | 0,000 | 0,000 | 0,05 |
| 25 | 0,0546 | -68,2 | 1,0000 | -1,7 | 0,000 | 0,000 | 0,05 |
| 31,5 | 0,0763 | -54,1 | 0,9999 | -2,1 | 0,000 | 0,000 | 0,05 |
| 40 | 0,102 | -42,9 | 0,9999 | -2,7 | 0,000 | 0,000 | 0,05 |
| 50 | 0,129 | -34,1 | 0,9998 | -3,4 | 0,000 | 0,000 | 0,05 |
| 63 | 0,155 | -27,1 | 0,9996 | -4,2 | 0,001 | 0,000 | 0,05 |
| 80 | 0,178 | -21,5 | 0,9992 | -5,3 | 0,002 | 0,001 | 0,05 |
| 100 | 0,196 | -17,0 | 0,9987 | -6,7 | 0,003 | 0,001 | 0,05 |
| 125 | 0,210 | -13,5 | 0,9977 | -8,5 | 0,005 | 0,002 | 0,05 |
| 160 | 0,220 | -10,7 | 0,9962 | -10,6 | 0,008 | 0,003 | 0,05 |
| 200 | 0,226 | -8,50 | 0,9939 | -13,4 | 0,012 | 0,005 | 0,05 |
| 250 | 0,230 | -6,74 | 0,9901 | -16,9 | 0,020 | 0,008 | 0,05 |
| 315 | 0,233 | -5,33 | 0,9843 | -21,2 | 0,031 | 0,013 | 0,05 |
| 400 | 0,235 | -4,20 | 0,9752 | -26,7 | 0,049 | 0,020 | 0,05 |
| 500 | 0,236 | -3,30 | 0,9613 | -33,6 | 0,076 | 0,031 | 0,05 |
| 630 | 0,237 | -2,58 | 0,9402 | -42,1 | 0,116 | 0,049 | 0,05 |
| 800 | 0,237 | -1,99 | 0,9093 | -52,9 | 0,173 | 0,074 | 0,05 |
| 1000 | 0,238 | -1,50 | 0,8658 | -66,3 | 0,250 | 0,110 | 0,06 |
| 1250 | 0,238 | -1,10 | 0,8080 | -83,1 | 0,347 | 0,159 | 0,07 |
| 1600 | 0,238 | -0,748 | 0,7382 | -104,4 | 0,455 | 0,220 | 0,08 |
| 2000 | 0,238 | -0,426 | 0,6667 | -131,8 | 0,555 | 0,289 | 0,09 |
| 2500 | 0,238 | -0,102 | 0,6188 | -167,7 | 0,617 | 0,356 | 0,10 |
| 3150 | 0,238 | 0,284 | 0,6401 | 146,7 | 0,590 | 0,398 | 0,11 |
| 4000 | 0,238 | 0,936 | 0,7775 | 92,1 | 0,395 | 0,380 | 0,12 |
| 5000 | 0,238 | 4,50 | 0,9778 | 25,0 | 0,044 | 0,270 | 0,14 |
| 6300 | 0,238 | -1,68 | 0,8834 | -60,9 | 0,220 | 0,178 | 0,15 |
| 8000 | 0,238 | -0,0791 | 0,6174 | -170,4 | 0,619 | 0,248 | 0,17 |
| 10000 | 0,238 | 2,06 | 0,9139 | 51,3 | 0,165 | 0,274 | 0,19 |
| 12500 | 0,238 | -0,562 | 0,6962 | -119,2 | 0,515 | 0,230 | 0,21 |
| 16000 | 0,238 | 5,41 | 0,9844 | 20,9 | 0,031 | 0,253 | 0,24 |
| 20000 | 0,238 | 0,744 | 0,7373 | 104,6 | 0,456 | 0,248 | 0,27 |

</details>

### `moqueta_gruesa_hormigon` · Moqueta gruesa pegada sobre hormigón

Uso: suelo. Confianza: **media**. Espesor de pelo supuesto: 10 mm.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 7 mm (BRAS: mat_CR3_floor).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 10,0 mm, σ = 26415 Pa·s/m², φ = 0,950

Fondo: pared rígida.

Parámetros ajustados: sigma = 26415.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,035, máximo 0,107):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,01 | 0,05 | 0,14 | 0,30 | 0,49 | 0,66 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,22 | -206 | 0,9999 | -0,6 | 0,000 | 0,000 | 0,05 |
| 25 | 1,22 | -164 | 0,9999 | -0,7 | 0,000 | 0,001 | 0,05 |
| 31,5 | 1,22 | -130 | 0,9999 | -0,9 | 0,000 | 0,001 | 0,05 |
| 40 | 1,22 | -103 | 0,9998 | -1,1 | 0,000 | 0,001 | 0,05 |
| 50 | 1,22 | -82,0 | 0,9996 | -1,4 | 0,001 | 0,002 | 0,05 |
| 63 | 1,22 | -65,1 | 0,9994 | -1,8 | 0,001 | 0,003 | 0,05 |
| 80 | 1,21 | -51,8 | 0,9991 | -2,2 | 0,002 | 0,005 | 0,05 |
| 100 | 1,21 | -41,2 | 0,9986 | -2,8 | 0,003 | 0,008 | 0,05 |
| 125 | 1,21 | -32,7 | 0,9978 | -3,5 | 0,004 | 0,013 | 0,05 |
| 160 | 1,20 | -26,0 | 0,9965 | -4,4 | 0,007 | 0,020 | 0,05 |
| 200 | 1,19 | -20,7 | 0,9945 | -5,5 | 0,011 | 0,030 | 0,05 |
| 250 | 1,18 | -16,5 | 0,9915 | -6,9 | 0,017 | 0,045 | 0,05 |
| 315 | 1,15 | -13,2 | 0,9871 | -8,6 | 0,026 | 0,067 | 0,05 |
| 400 | 1,12 | -10,6 | 0,9806 | -10,7 | 0,038 | 0,096 | 0,05 |
| 500 | 1,07 | -8,51 | 0,9717 | -13,2 | 0,056 | 0,135 | 0,05 |
| 630 | 1,00 | -6,87 | 0,9601 | -16,2 | 0,078 | 0,183 | 0,06 |
| 800 | 0,914 | -5,56 | 0,9456 | -19,9 | 0,106 | 0,239 | 0,06 |
| 1000 | 0,812 | -4,51 | 0,9287 | -24,3 | 0,138 | 0,301 | 0,07 |
| 1250 | 0,703 | -3,65 | 0,9092 | -29,7 | 0,173 | 0,365 | 0,08 |
| 1600 | 0,598 | -2,94 | 0,8864 | -36,4 | 0,214 | 0,430 | 0,09 |
| 2000 | 0,507 | -2,33 | 0,8584 | -44,8 | 0,263 | 0,494 | 0,10 |
| 2500 | 0,435 | -1,82 | 0,8218 | -55,5 | 0,325 | 0,554 | 0,11 |
| 3150 | 0,384 | -1,38 | 0,7722 | -69,3 | 0,404 | 0,611 | 0,13 |
| 4000 | 0,354 | -0,988 | 0,7043 | -87,1 | 0,504 | 0,665 | 0,14 |
| 5000 | 0,345 | -0,638 | 0,6145 | -110,4 | 0,622 | 0,715 | 0,16 |
| 6300 | 0,362 | -0,302 | 0,5066 | -142,1 | 0,743 | 0,763 | 0,18 |
| 8000 | 0,425 | 0,0491 | 0,4050 | 173,1 | 0,836 | 0,801 | 0,20 |
| 10000 | 0,610 | 0,474 | 0,3654 | 113,1 | 0,867 | 0,826 | 0,23 |
| 12500 | 1,33 | 0,992 | 0,4129 | 48,7 | 0,830 | 0,835 | 0,25 |
| 16000 | 2,47 | -0,788 | 0,4691 | -15,4 | 0,780 | 0,842 | 0,28 |
| 20000 | 0,673 | -0,666 | 0,4123 | -94,4 | 0,830 | 0,874 | 0,32 |

</details>

### `moqueta_sobre_fieltro` · Moqueta gruesa sobre fieltro

Uso: suelo. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 7 mm (BRAS: mat_CR3_floor).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 21,8 mm, σ = 2,05·10^5 Pa·s/m², φ = 0,950

Fondo: pared rígida.

Parámetros ajustados: d = 0,0218, sigma = 2,05·10^5.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,051, máximo 0,089):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,11 | 0,28 | 0,49 | 0,64 | 0,73 | 0,82 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 3,66 | -94,4 | 0,9992 | -1,2 | 0,002 | 0,003 | 0,05 |
| 25 | 3,66 | -75,0 | 0,9987 | -1,5 | 0,003 | 0,005 | 0,05 |
| 31,5 | 3,66 | -59,6 | 0,9979 | -1,9 | 0,004 | 0,008 | 0,05 |
| 40 | 3,66 | -47,4 | 0,9968 | -2,4 | 0,006 | 0,013 | 0,05 |
| 50 | 3,66 | -37,7 | 0,9949 | -3,0 | 0,010 | 0,020 | 0,05 |
| 63 | 3,66 | -29,9 | 0,9920 | -3,8 | 0,016 | 0,030 | 0,05 |
| 80 | 3,66 | -23,8 | 0,9875 | -4,7 | 0,025 | 0,046 | 0,05 |
| 100 | 3,66 | -19,0 | 0,9806 | -5,8 | 0,038 | 0,070 | 0,05 |
| 125 | 3,65 | -15,1 | 0,9703 | -7,2 | 0,058 | 0,103 | 0,05 |
| 160 | 3,65 | -12,1 | 0,9554 | -8,7 | 0,087 | 0,148 | 0,05 |
| 200 | 3,64 | -9,68 | 0,9347 | -10,4 | 0,126 | 0,206 | 0,05 |
| 250 | 3,62 | -7,80 | 0,9076 | -12,1 | 0,176 | 0,275 | 0,05 |
| 315 | 3,60 | -6,33 | 0,8745 | -13,7 | 0,235 | 0,351 | 0,05 |
| 400 | 3,56 | -5,19 | 0,8377 | -15,0 | 0,298 | 0,428 | 0,05 |
| 500 | 3,51 | -4,32 | 0,8001 | -16,1 | 0,360 | 0,498 | 0,05 |
| 630 | 3,43 | -3,67 | 0,7649 | -16,9 | 0,415 | 0,557 | 0,06 |
| 800 | 3,32 | -3,18 | 0,7336 | -17,6 | 0,462 | 0,605 | 0,06 |
| 1000 | 3,16 | -2,81 | 0,7061 | -18,4 | 0,501 | 0,644 | 0,07 |
| 1250 | 2,97 | -2,53 | 0,6807 | -19,6 | 0,537 | 0,676 | 0,08 |
| 1600 | 2,74 | -2,28 | 0,6552 | -21,3 | 0,571 | 0,705 | 0,09 |
| 2000 | 2,50 | -2,06 | 0,6270 | -23,5 | 0,607 | 0,733 | 0,10 |
| 2500 | 2,26 | -1,83 | 0,5947 | -26,1 | 0,646 | 0,762 | 0,11 |
| 3150 | 2,06 | -1,61 | 0,5579 | -29,0 | 0,689 | 0,791 | 0,13 |
| 4000 | 1,88 | -1,40 | 0,5173 | -31,9 | 0,732 | 0,820 | 0,14 |
| 5000 | 1,74 | -1,22 | 0,4745 | -34,9 | 0,775 | 0,846 | 0,16 |
| 6300 | 1,62 | -1,05 | 0,4313 | -37,7 | 0,814 | 0,869 | 0,18 |
| 8000 | 1,52 | -0,902 | 0,3887 | -40,5 | 0,849 | 0,889 | 0,20 |
| 10000 | 1,43 | -0,773 | 0,3470 | -43,3 | 0,880 | 0,905 | 0,23 |
| 12500 | 1,36 | -0,658 | 0,3060 | -45,9 | 0,906 | 0,919 | 0,25 |
| 16000 | 1,30 | -0,555 | 0,2663 | -48,2 | 0,929 | 0,930 | 0,28 |
| 20000 | 1,25 | -0,463 | 0,2293 | -49,9 | 0,947 | 0,938 | 0,32 |

</details>

### `moqueta_fina` · Moqueta fina de exterior/interior

Uso: suelo. Confianza: **media**. Espesor supuesto: 5 mm.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 3 mm (BRAS: mat_CR2_floor).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 6,75·10^5 Pa·s/m², φ = 0,950

Fondo: pared rígida.

Parámetros ajustados: sigma = 6,75·10^5.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).; Y. Miki, "Acoustical properties of porous materials — Modifications of Delany–Bazley models", J. Acoust. Soc. Jpn. (E) 11(1), 19–24 (1990).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,015, máximo 0,029):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,01 | 0,02 | 0,07 | 0,22 | 0,46 | 0,66 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 2,80 | -412 | 1,0000 | -0,3 | 0,000 | 0,000 | 0,05 |
| 25 | 2,80 | -327 | 0,9999 | -0,4 | 0,000 | 0,000 | 0,05 |
| 31,5 | 2,80 | -260 | 0,9999 | -0,4 | 0,000 | 0,000 | 0,05 |
| 40 | 2,80 | -206 | 0,9999 | -0,6 | 0,000 | 0,001 | 0,05 |
| 50 | 2,80 | -164 | 0,9998 | -0,7 | 0,000 | 0,001 | 0,05 |
| 63 | 2,80 | -130 | 0,9997 | -0,9 | 0,001 | 0,001 | 0,05 |
| 80 | 2,80 | -103 | 0,9995 | -1,1 | 0,001 | 0,002 | 0,05 |
| 100 | 2,80 | -82,2 | 0,9992 | -1,4 | 0,002 | 0,003 | 0,05 |
| 125 | 2,80 | -65,3 | 0,9987 | -1,8 | 0,003 | 0,005 | 0,05 |
| 160 | 2,80 | -51,9 | 0,9979 | -2,2 | 0,004 | 0,008 | 0,05 |
| 200 | 2,80 | -41,2 | 0,9967 | -2,8 | 0,007 | 0,013 | 0,05 |
| 250 | 2,80 | -32,7 | 0,9948 | -3,5 | 0,010 | 0,020 | 0,05 |
| 315 | 2,80 | -26,0 | 0,9919 | -4,4 | 0,016 | 0,031 | 0,05 |
| 400 | 2,80 | -20,7 | 0,9873 | -5,4 | 0,025 | 0,047 | 0,05 |
| 500 | 2,80 | -16,5 | 0,9802 | -6,8 | 0,039 | 0,071 | 0,05 |
| 630 | 2,79 | -13,1 | 0,9695 | -8,3 | 0,060 | 0,105 | 0,05 |
| 800 | 2,79 | -10,5 | 0,9538 | -10,2 | 0,090 | 0,152 | 0,05 |
| 1000 | 2,79 | -8,36 | 0,9314 | -12,3 | 0,132 | 0,213 | 0,05 |
| 1250 | 2,78 | -6,70 | 0,9012 | -14,5 | 0,188 | 0,287 | 0,05 |
| 1600 | 2,77 | -5,40 | 0,8631 | -16,8 | 0,255 | 0,371 | 0,06 |
| 2000 | 2,75 | -4,39 | 0,8187 | -18,8 | 0,330 | 0,457 | 0,07 |
| 2500 | 2,72 | -3,61 | 0,7714 | -20,4 | 0,405 | 0,537 | 0,07 |
| 3150 | 2,68 | -3,01 | 0,7252 | -21,6 | 0,474 | 0,607 | 0,08 |
| 4000 | 2,61 | -2,56 | 0,6832 | -22,5 | 0,533 | 0,664 | 0,09 |
| 5000 | 2,53 | -2,22 | 0,6466 | -23,3 | 0,582 | 0,708 | 0,10 |
| 6300 | 2,41 | -1,96 | 0,6142 | -24,4 | 0,623 | 0,742 | 0,12 |
| 8000 | 2,27 | -1,76 | 0,5840 | -25,9 | 0,659 | 0,771 | 0,13 |
| 10000 | 2,11 | -1,58 | 0,5532 | -28,0 | 0,694 | 0,796 | 0,15 |
| 12500 | 1,94 | -1,41 | 0,5198 | -30,6 | 0,730 | 0,820 | 0,17 |
| 16000 | 1,78 | -1,25 | 0,4827 | -33,7 | 0,767 | 0,843 | 0,19 |
| 20000 | 1,65 | -1,09 | 0,4419 | -36,9 | 0,805 | 0,865 | 0,21 |

</details>

### `hormigon_liso` · Hormigón liso / terrazo

Uso: pared, suelo, techo. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 4 mm (BRAS: mat_CR4_concrete).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 6,41·10^7 Pa·s/m², φ = 0,0390

Fondo: pared rígida.

Parámetros ajustados: sigma = 6,41·10^7, phi = 0,0390.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,006, máximo 0,009):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,00 | 0,00 | 0,01 | 0,01 | 0,02 | 0,03 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 259 | -10029 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 25 | 259 | -7967 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 31,5 | 259 | -6329 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 40 | 259 | -5029 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 50 | 259 | -3996 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 63 | 259 | -3175 | 0,9999 | -0,0 | 0,000 | 0,000 | 0,05 |
| 80 | 259 | -2524 | 0,9999 | -0,0 | 0,000 | 0,000 | 0,05 |
| 100 | 259 | -2007 | 0,9999 | -0,1 | 0,000 | 0,001 | 0,05 |
| 125 | 259 | -1598 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 160 | 258 | -1273 | 0,9997 | -0,1 | 0,001 | 0,001 | 0,05 |
| 200 | 258 | -1016 | 0,9995 | -0,1 | 0,001 | 0,002 | 0,05 |
| 250 | 257 | -813 | 0,9993 | -0,1 | 0,001 | 0,003 | 0,05 |
| 315 | 257 | -653 | 0,9990 | -0,2 | 0,002 | 0,004 | 0,05 |
| 400 | 255 | -528 | 0,9985 | -0,2 | 0,003 | 0,006 | 0,05 |
| 500 | 253 | -431 | 0,9980 | -0,2 | 0,004 | 0,008 | 0,05 |
| 630 | 250 | -356 | 0,9974 | -0,2 | 0,005 | 0,010 | 0,05 |
| 800 | 245 | -300 | 0,9967 | -0,2 | 0,007 | 0,013 | 0,05 |
| 1000 | 238 | -258 | 0,9961 | -0,2 | 0,008 | 0,015 | 0,05 |
| 1250 | 228 | -227 | 0,9956 | -0,3 | 0,009 | 0,017 | 0,06 |
| 1600 | 215 | -203 | 0,9951 | -0,3 | 0,010 | 0,019 | 0,07 |
| 2000 | 198 | -185 | 0,9946 | -0,3 | 0,011 | 0,021 | 0,08 |
| 2500 | 180 | -169 | 0,9941 | -0,3 | 0,012 | 0,023 | 0,09 |
| 3150 | 161 | -153 | 0,9935 | -0,4 | 0,013 | 0,025 | 0,10 |
| 4000 | 143 | -138 | 0,9928 | -0,4 | 0,014 | 0,028 | 0,11 |
| 5000 | 127 | -123 | 0,9919 | -0,5 | 0,016 | 0,031 | 0,12 |
| 6300 | 113 | -109 | 0,9909 | -0,5 | 0,018 | 0,035 | 0,14 |
| 8000 | 101 | -96,5 | 0,9897 | -0,6 | 0,020 | 0,040 | 0,15 |
| 10000 | 90,9 | -85,4 | 0,9884 | -0,6 | 0,023 | 0,044 | 0,17 |
| 12500 | 81,7 | -75,5 | 0,9869 | -0,7 | 0,026 | 0,050 | 0,19 |
| 16000 | 73,6 | -66,7 | 0,9852 | -0,8 | 0,029 | 0,056 | 0,21 |
| 20000 | 66,4 | -58,8 | 0,9833 | -0,9 | 0,033 | 0,063 | 0,24 |

</details>

### `hormigon_rugoso` · Hormigón rugoso sin pintar

Uso: pared, techo. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 5 mm (BRAS: mat_CR2_concrete).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 4,66·10^7 Pa·s/m², φ = 0,178

Fondo: pared rígida.

Parámetros ajustados: sigma = 4,66·10^7, phi = 0,178.

Fuentes: Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik).

Contraste con la α publicada de Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik). (ajuste; error medio 0,007, máximo 0,012):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,01 | 0,02 | 0,03 | 0,03 | 0,05 | 0,07 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 188 | -2196 | 0,9999 | -0,1 | 0,000 | 0,000 | 0,05 |
| 25 | 188 | -1746 | 0,9999 | -0,1 | 0,000 | 0,000 | 0,05 |
| 31,5 | 188 | -1389 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 40 | 188 | -1105 | 0,9997 | -0,1 | 0,001 | 0,001 | 0,05 |
| 50 | 187 | -881 | 0,9995 | -0,1 | 0,001 | 0,002 | 0,05 |
| 63 | 187 | -704 | 0,9993 | -0,2 | 0,001 | 0,003 | 0,05 |
| 80 | 187 | -563 | 0,9989 | -0,2 | 0,002 | 0,004 | 0,05 |
| 100 | 186 | -453 | 0,9985 | -0,2 | 0,003 | 0,006 | 0,05 |
| 125 | 185 | -367 | 0,9978 | -0,2 | 0,004 | 0,009 | 0,05 |
| 160 | 183 | -301 | 0,9970 | -0,3 | 0,006 | 0,012 | 0,05 |
| 200 | 181 | -250 | 0,9962 | -0,3 | 0,008 | 0,015 | 0,05 |
| 250 | 177 | -211 | 0,9953 | -0,3 | 0,009 | 0,018 | 0,05 |
| 315 | 171 | -182 | 0,9945 | -0,3 | 0,011 | 0,021 | 0,05 |
| 400 | 163 | -161 | 0,9938 | -0,4 | 0,012 | 0,024 | 0,05 |
| 500 | 153 | -146 | 0,9932 | -0,4 | 0,014 | 0,026 | 0,05 |
| 630 | 141 | -133 | 0,9925 | -0,4 | 0,015 | 0,029 | 0,05 |
| 800 | 127 | -121 | 0,9918 | -0,5 | 0,016 | 0,032 | 0,05 |
| 1000 | 113 | -110 | 0,9910 | -0,5 | 0,018 | 0,035 | 0,06 |
| 1250 | 100 | -99,1 | 0,9900 | -0,6 | 0,020 | 0,038 | 0,07 |
| 1600 | 88,6 | -88,4 | 0,9888 | -0,6 | 0,022 | 0,043 | 0,08 |
| 2000 | 78,8 | -78,6 | 0,9874 | -0,7 | 0,025 | 0,048 | 0,09 |
| 2500 | 70,2 | -69,9 | 0,9858 | -0,8 | 0,028 | 0,053 | 0,10 |
| 3150 | 62,6 | -62,3 | 0,9841 | -0,9 | 0,032 | 0,060 | 0,11 |
| 4000 | 55,9 | -55,4 | 0,9821 | -1,0 | 0,035 | 0,067 | 0,12 |
| 5000 | 49,8 | -49,4 | 0,9800 | -1,1 | 0,040 | 0,074 | 0,14 |
| 6300 | 44,5 | -44,0 | 0,9775 | -1,3 | 0,044 | 0,083 | 0,15 |
| 8000 | 39,7 | -39,1 | 0,9748 | -1,4 | 0,050 | 0,092 | 0,17 |
| 10000 | 35,5 | -34,8 | 0,9717 | -1,6 | 0,056 | 0,102 | 0,19 |
| 12500 | 31,7 | -30,9 | 0,9682 | -1,8 | 0,063 | 0,114 | 0,21 |
| 16000 | 28,3 | -27,5 | 0,9643 | -2,0 | 0,070 | 0,126 | 0,24 |
| 20000 | 25,3 | -24,4 | 0,9599 | -2,3 | 0,079 | 0,141 | 0,27 |

</details>

### `bloque_hormigon_visto` · Bloque de hormigón visto (poroso, sin pintar)

Uso: pared. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 10 mm (asignada: juntas y poros del bloque).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 17,2 mm, σ = 1,78·10^6 Pa·s/m², φ = 0,950

Fondo: pared rígida.

Parámetros ajustados: d = 0,0172, sigma = 1,78·10^6.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,137, máximo 0,256):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,14 | 0,18 | 0,24 | 0,31 | 0,40 | 0,50 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 24,6 | -121 | 0,9968 | -0,9 | 0,006 | 0,013 | 0,05 |
| 25 | 24,6 | -96,3 | 0,9950 | -1,1 | 0,010 | 0,019 | 0,05 |
| 31,5 | 24,5 | -77,1 | 0,9925 | -1,3 | 0,015 | 0,029 | 0,05 |
| 40 | 24,5 | -62,0 | 0,9890 | -1,6 | 0,022 | 0,042 | 0,05 |
| 50 | 24,3 | -50,1 | 0,9844 | -1,9 | 0,031 | 0,058 | 0,05 |
| 63 | 24,1 | -40,9 | 0,9789 | -2,1 | 0,042 | 0,077 | 0,05 |
| 80 | 23,8 | -33,9 | 0,9726 | -2,3 | 0,054 | 0,099 | 0,05 |
| 100 | 23,3 | -28,5 | 0,9663 | -2,4 | 0,066 | 0,119 | 0,05 |
| 125 | 22,6 | -24,6 | 0,9603 | -2,5 | 0,078 | 0,138 | 0,05 |
| 160 | 21,7 | -21,6 | 0,9549 | -2,6 | 0,088 | 0,155 | 0,05 |
| 200 | 20,4 | -19,5 | 0,9500 | -2,8 | 0,098 | 0,170 | 0,05 |
| 250 | 18,8 | -17,7 | 0,9453 | -3,0 | 0,106 | 0,184 | 0,05 |
| 315 | 17,0 | -16,2 | 0,9402 | -3,4 | 0,116 | 0,199 | 0,05 |
| 400 | 15,2 | -14,7 | 0,9344 | -3,8 | 0,127 | 0,215 | 0,05 |
| 500 | 13,5 | -13,3 | 0,9274 | -4,3 | 0,140 | 0,234 | 0,06 |
| 630 | 11,9 | -11,8 | 0,9191 | -4,8 | 0,155 | 0,256 | 0,07 |
| 800 | 10,6 | -10,5 | 0,9096 | -5,4 | 0,173 | 0,281 | 0,08 |
| 1000 | 9,44 | -9,37 | 0,8989 | -6,1 | 0,192 | 0,307 | 0,09 |
| 1250 | 8,42 | -8,33 | 0,8871 | -6,8 | 0,213 | 0,335 | 0,10 |
| 1600 | 7,52 | -7,41 | 0,8742 | -7,6 | 0,236 | 0,364 | 0,11 |
| 2000 | 6,72 | -6,60 | 0,8598 | -8,6 | 0,261 | 0,395 | 0,12 |
| 2500 | 6,00 | -5,86 | 0,8439 | -9,6 | 0,288 | 0,427 | 0,14 |
| 3150 | 5,37 | -5,21 | 0,8264 | -10,7 | 0,317 | 0,461 | 0,15 |
| 4000 | 4,80 | -4,63 | 0,8070 | -12,0 | 0,349 | 0,496 | 0,17 |
| 5000 | 4,30 | -4,11 | 0,7857 | -13,4 | 0,383 | 0,532 | 0,19 |
| 6300 | 3,86 | -3,64 | 0,7622 | -15,0 | 0,419 | 0,568 | 0,21 |
| 8000 | 3,46 | -3,22 | 0,7366 | -16,8 | 0,457 | 0,605 | 0,24 |
| 10000 | 3,12 | -2,84 | 0,7085 | -18,7 | 0,498 | 0,641 | 0,27 |
| 12500 | 2,81 | -2,51 | 0,6779 | -20,8 | 0,540 | 0,678 | 0,30 |
| 16000 | 2,55 | -2,20 | 0,6449 | -23,1 | 0,584 | 0,713 | 0,34 |
| 20000 | 2,31 | -1,93 | 0,6093 | -25,6 | 0,629 | 0,747 | 0,38 |

</details>

### `bloque_hormigon_pintado` · Bloque de hormigón pintado

Uso: pared. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 10 mm (asignada: juntas del bloque).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 3,99·10^7 Pa·s/m², φ = 0,510

Fondo: pared rígida.

Parámetros ajustados: sigma = 3,99·10^7, phi = 0,510.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,026, máximo 0,076):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,02 | 0,03 | 0,04 | 0,06 | 0,08 | 0,12 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 160 | -773 | 0,9995 | -0,1 | 0,001 | 0,002 | 0,05 |
| 25 | 160 | -617 | 0,9992 | -0,2 | 0,002 | 0,003 | 0,05 |
| 31,5 | 160 | -494 | 0,9988 | -0,2 | 0,002 | 0,005 | 0,05 |
| 40 | 159 | -397 | 0,9983 | -0,2 | 0,003 | 0,007 | 0,05 |
| 50 | 158 | -322 | 0,9975 | -0,3 | 0,005 | 0,010 | 0,05 |
| 63 | 157 | -263 | 0,9967 | -0,3 | 0,007 | 0,013 | 0,05 |
| 80 | 155 | -218 | 0,9957 | -0,3 | 0,009 | 0,017 | 0,05 |
| 100 | 152 | -184 | 0,9947 | -0,4 | 0,011 | 0,021 | 0,05 |
| 125 | 147 | -159 | 0,9937 | -0,4 | 0,013 | 0,024 | 0,05 |
| 160 | 140 | -140 | 0,9929 | -0,4 | 0,014 | 0,027 | 0,05 |
| 200 | 132 | -126 | 0,9921 | -0,4 | 0,016 | 0,030 | 0,05 |
| 250 | 121 | -115 | 0,9913 | -0,5 | 0,017 | 0,033 | 0,05 |
| 315 | 110 | -105 | 0,9905 | -0,5 | 0,019 | 0,036 | 0,05 |
| 400 | 97,9 | -95,4 | 0,9896 | -0,6 | 0,021 | 0,040 | 0,05 |
| 500 | 86,7 | -85,9 | 0,9884 | -0,7 | 0,023 | 0,044 | 0,06 |
| 630 | 76,7 | -76,7 | 0,9871 | -0,7 | 0,026 | 0,049 | 0,07 |
| 800 | 68,2 | -68,3 | 0,9855 | -0,8 | 0,029 | 0,055 | 0,08 |
| 1000 | 60,7 | -60,7 | 0,9837 | -0,9 | 0,032 | 0,061 | 0,09 |
| 1250 | 54,1 | -54,1 | 0,9817 | -1,1 | 0,036 | 0,068 | 0,10 |
| 1600 | 48,3 | -48,2 | 0,9795 | -1,2 | 0,041 | 0,076 | 0,11 |
| 2000 | 43,0 | -43,0 | 0,9770 | -1,3 | 0,045 | 0,084 | 0,12 |
| 2500 | 38,4 | -38,3 | 0,9742 | -1,5 | 0,051 | 0,094 | 0,14 |
| 3150 | 34,2 | -34,1 | 0,9711 | -1,7 | 0,057 | 0,104 | 0,15 |
| 4000 | 30,5 | -30,4 | 0,9676 | -1,9 | 0,064 | 0,115 | 0,17 |
| 5000 | 27,2 | -27,1 | 0,9637 | -2,1 | 0,071 | 0,128 | 0,19 |
| 6300 | 24,2 | -24,1 | 0,9594 | -2,4 | 0,080 | 0,142 | 0,21 |
| 8000 | 21,6 | -21,5 | 0,9545 | -2,7 | 0,089 | 0,157 | 0,24 |
| 10000 | 19,3 | -19,1 | 0,9491 | -3,0 | 0,099 | 0,173 | 0,27 |
| 12500 | 17,2 | -17,0 | 0,9430 | -3,3 | 0,111 | 0,191 | 0,30 |
| 16000 | 15,3 | -15,2 | 0,9362 | -3,7 | 0,123 | 0,210 | 0,34 |
| 20000 | 13,7 | -13,5 | 0,9286 | -4,2 | 0,138 | 0,231 | 0,38 |

</details>

### `ladrillo_visto` · Ladrillo visto sin vidriar

Uso: pared. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 30 mm (BRAS: mat_CR4_brickwall).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 4,74·10^7 Pa·s/m², φ = 0,224

Fondo: pared rígida.

Parámetros ajustados: sigma = 4,74·10^7, phi = 0,224.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,006, máximo 0,018):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,01 | 0,02 | 0,03 | 0,04 | 0,05 | 0,07 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 191 | -1747 | 0,9999 | -0,1 | 0,000 | 0,001 | 0,05 |
| 25 | 191 | -1390 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 31,5 | 191 | -1106 | 0,9997 | -0,1 | 0,001 | 0,001 | 0,05 |
| 40 | 191 | -882 | 0,9995 | -0,1 | 0,001 | 0,002 | 0,05 |
| 50 | 190 | -704 | 0,9993 | -0,2 | 0,001 | 0,003 | 0,05 |
| 63 | 190 | -564 | 0,9989 | -0,2 | 0,002 | 0,004 | 0,05 |
| 80 | 189 | -454 | 0,9984 | -0,2 | 0,003 | 0,006 | 0,05 |
| 100 | 188 | -368 | 0,9978 | -0,2 | 0,004 | 0,009 | 0,05 |
| 125 | 186 | -302 | 0,9970 | -0,3 | 0,006 | 0,012 | 0,05 |
| 160 | 184 | -251 | 0,9962 | -0,3 | 0,008 | 0,015 | 0,06 |
| 200 | 179 | -212 | 0,9954 | -0,3 | 0,009 | 0,018 | 0,07 |
| 250 | 174 | -184 | 0,9946 | -0,3 | 0,011 | 0,021 | 0,07 |
| 315 | 165 | -163 | 0,9939 | -0,3 | 0,012 | 0,024 | 0,08 |
| 400 | 155 | -147 | 0,9932 | -0,4 | 0,013 | 0,026 | 0,09 |
| 500 | 142 | -134 | 0,9926 | -0,4 | 0,015 | 0,029 | 0,10 |
| 630 | 128 | -123 | 0,9919 | -0,4 | 0,016 | 0,031 | 0,12 |
| 800 | 114 | -111 | 0,9911 | -0,5 | 0,018 | 0,034 | 0,13 |
| 1000 | 101 | -100 | 0,9901 | -0,6 | 0,020 | 0,038 | 0,15 |
| 1250 | 89,3 | -89,3 | 0,9889 | -0,6 | 0,022 | 0,042 | 0,17 |
| 1600 | 79,4 | -79,4 | 0,9875 | -0,7 | 0,025 | 0,047 | 0,19 |
| 2000 | 70,8 | -70,6 | 0,9859 | -0,8 | 0,028 | 0,053 | 0,21 |
| 2500 | 63,1 | -62,9 | 0,9842 | -0,9 | 0,031 | 0,059 | 0,23 |
| 3150 | 56,3 | -56,0 | 0,9823 | -1,0 | 0,035 | 0,066 | 0,26 |
| 4000 | 50,2 | -49,9 | 0,9802 | -1,1 | 0,039 | 0,073 | 0,29 |
| 5000 | 44,8 | -44,5 | 0,9778 | -1,3 | 0,044 | 0,082 | 0,33 |
| 6300 | 40,0 | -39,6 | 0,9751 | -1,4 | 0,049 | 0,091 | 0,37 |
| 8000 | 35,7 | -35,2 | 0,9720 | -1,6 | 0,055 | 0,101 | 0,42 |
| 10000 | 31,8 | -31,4 | 0,9686 | -1,8 | 0,062 | 0,112 | 0,47 |
| 12500 | 28,4 | -27,9 | 0,9648 | -2,0 | 0,069 | 0,125 | 0,52 |
| 16000 | 25,4 | -24,8 | 0,9605 | -2,3 | 0,077 | 0,138 | 0,59 |
| 20000 | 22,7 | -22,0 | 0,9557 | -2,5 | 0,087 | 0,153 | 0,66 |

</details>

### `ladrillo_pintado` · Ladrillo pintado

Uso: pared. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 30 mm (BRAS: mat_CR4_brickwall).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 5,95·10^7 Pa·s/m², φ = 0,0525

Fondo: pared rígida.

Parámetros ajustados: sigma = 5,95·10^7, phi = 0,0525.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,005, máximo 0,009):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,00 | 0,00 | 0,01 | 0,02 | 0,02 | 0,03 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 240 | -7457 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 25 | 240 | -5924 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 31,5 | 240 | -4706 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 40 | 240 | -3739 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 50 | 240 | -2972 | 0,9999 | -0,0 | 0,000 | 0,000 | 0,05 |
| 63 | 240 | -2362 | 0,9999 | -0,0 | 0,000 | 0,000 | 0,05 |
| 80 | 240 | -1879 | 0,9999 | -0,1 | 0,000 | 0,001 | 0,05 |
| 100 | 240 | -1495 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 125 | 240 | -1191 | 0,9997 | -0,1 | 0,001 | 0,001 | 0,05 |
| 160 | 239 | -951 | 0,9995 | -0,1 | 0,001 | 0,002 | 0,06 |
| 200 | 239 | -761 | 0,9992 | -0,1 | 0,002 | 0,003 | 0,07 |
| 250 | 238 | -611 | 0,9989 | -0,2 | 0,002 | 0,004 | 0,07 |
| 315 | 237 | -494 | 0,9984 | -0,2 | 0,003 | 0,006 | 0,08 |
| 400 | 235 | -403 | 0,9978 | -0,2 | 0,004 | 0,009 | 0,09 |
| 500 | 232 | -333 | 0,9972 | -0,2 | 0,006 | 0,011 | 0,10 |
| 630 | 227 | -280 | 0,9965 | -0,2 | 0,007 | 0,014 | 0,12 |
| 800 | 221 | -241 | 0,9959 | -0,3 | 0,008 | 0,016 | 0,13 |
| 1000 | 212 | -212 | 0,9953 | -0,3 | 0,009 | 0,018 | 0,15 |
| 1250 | 199 | -190 | 0,9948 | -0,3 | 0,010 | 0,020 | 0,17 |
| 1600 | 184 | -173 | 0,9942 | -0,3 | 0,011 | 0,022 | 0,19 |
| 2000 | 167 | -158 | 0,9937 | -0,3 | 0,013 | 0,024 | 0,21 |
| 2500 | 149 | -143 | 0,9931 | -0,4 | 0,014 | 0,027 | 0,23 |
| 3150 | 133 | -129 | 0,9923 | -0,4 | 0,015 | 0,030 | 0,26 |
| 4000 | 118 | -115 | 0,9914 | -0,5 | 0,017 | 0,033 | 0,29 |
| 5000 | 105 | -102 | 0,9903 | -0,5 | 0,019 | 0,037 | 0,33 |
| 6300 | 93,5 | -90,8 | 0,9891 | -0,6 | 0,022 | 0,042 | 0,37 |
| 8000 | 83,7 | -80,5 | 0,9877 | -0,7 | 0,025 | 0,047 | 0,42 |
| 10000 | 75,1 | -71,4 | 0,9861 | -0,8 | 0,028 | 0,053 | 0,47 |
| 12500 | 67,3 | -63,2 | 0,9843 | -0,8 | 0,031 | 0,059 | 0,52 |
| 16000 | 60,5 | -55,9 | 0,9823 | -0,9 | 0,035 | 0,066 | 0,59 |
| 20000 | 54,5 | -49,4 | 0,9801 | -1,0 | 0,039 | 0,074 | 0,66 |

</details>

### `enlucido_yeso_liso` · Enlucido de yeso liso sobre fábrica

Uso: pared, techo. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 6 mm (BRAS: mat_CR2_plaster).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 3,76·10^7 Pa·s/m², φ = 0,0869

Fondo: pared rígida.

Parámetros ajustados: sigma = 3,76·10^7, phi = 0,0869.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,004, máximo 0,011):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,00 | 0,01 | 0,02 | 0,03 | 0,04 | 0,05 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 152 | -4502 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 25 | 152 | -3577 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 31,5 | 152 | -2842 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 40 | 152 | -2258 | 0,9999 | -0,1 | 0,000 | 0,000 | 0,05 |
| 50 | 152 | -1795 | 0,9999 | -0,1 | 0,000 | 0,000 | 0,05 |
| 63 | 152 | -1427 | 0,9999 | -0,1 | 0,000 | 0,001 | 0,05 |
| 80 | 151 | -1135 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 100 | 151 | -903 | 0,9996 | -0,1 | 0,001 | 0,001 | 0,05 |
| 125 | 151 | -720 | 0,9994 | -0,2 | 0,001 | 0,002 | 0,05 |
| 160 | 151 | -575 | 0,9991 | -0,2 | 0,002 | 0,003 | 0,05 |
| 200 | 151 | -460 | 0,9987 | -0,2 | 0,003 | 0,005 | 0,05 |
| 250 | 150 | -370 | 0,9981 | -0,3 | 0,004 | 0,007 | 0,05 |
| 315 | 149 | -300 | 0,9973 | -0,3 | 0,005 | 0,011 | 0,05 |
| 400 | 148 | -245 | 0,9964 | -0,3 | 0,007 | 0,014 | 0,05 |
| 500 | 146 | -203 | 0,9953 | -0,4 | 0,009 | 0,018 | 0,05 |
| 630 | 143 | -171 | 0,9943 | -0,4 | 0,011 | 0,022 | 0,05 |
| 800 | 138 | -148 | 0,9933 | -0,4 | 0,013 | 0,026 | 0,06 |
| 1000 | 132 | -131 | 0,9924 | -0,4 | 0,015 | 0,029 | 0,07 |
| 1250 | 124 | -118 | 0,9916 | -0,5 | 0,017 | 0,032 | 0,07 |
| 1600 | 114 | -107 | 0,9907 | -0,5 | 0,018 | 0,036 | 0,08 |
| 2000 | 103 | -97,9 | 0,9899 | -0,6 | 0,020 | 0,039 | 0,09 |
| 2500 | 92,2 | -88,8 | 0,9888 | -0,6 | 0,022 | 0,043 | 0,10 |
| 3150 | 81,7 | -79,9 | 0,9876 | -0,7 | 0,025 | 0,047 | 0,12 |
| 4000 | 72,5 | -71,2 | 0,9861 | -0,8 | 0,028 | 0,053 | 0,13 |
| 5000 | 64,6 | -63,2 | 0,9843 | -0,9 | 0,031 | 0,059 | 0,15 |
| 6300 | 57,7 | -56,1 | 0,9823 | -1,0 | 0,035 | 0,066 | 0,17 |
| 8000 | 51,6 | -49,7 | 0,9801 | -1,1 | 0,039 | 0,074 | 0,19 |
| 10000 | 46,3 | -44,1 | 0,9776 | -1,2 | 0,044 | 0,083 | 0,21 |
| 12500 | 41,5 | -39,1 | 0,9748 | -1,4 | 0,050 | 0,092 | 0,23 |
| 16000 | 37,3 | -34,6 | 0,9716 | -1,5 | 0,056 | 0,103 | 0,26 |
| 20000 | 33,6 | -30,5 | 0,9679 | -1,7 | 0,063 | 0,115 | 0,30 |

</details>

### `enlucido_rugoso` · Enlucido rugoso sobre rastrel

Uso: pared, techo. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 50 mm (BRAS: mat_CR3_structuredPlaster).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 5,18·10^7 Pa·s/m², φ = 0,129

Fondo: pared rígida.

Parámetros ajustados: sigma = 5,18·10^7, phi = 0,129.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,016, máximo 0,025):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,01 | 0,01 | 0,02 | 0,03 | 0,04 | 0,05 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 209 | -3028 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 25 | 209 | -2406 | 0,9999 | -0,0 | 0,000 | 0,000 | 0,05 |
| 31,5 | 209 | -1913 | 0,9999 | -0,1 | 0,000 | 0,000 | 0,05 |
| 40 | 209 | -1522 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 50 | 209 | -1211 | 0,9997 | -0,1 | 0,001 | 0,001 | 0,05 |
| 63 | 208 | -966 | 0,9996 | -0,1 | 0,001 | 0,002 | 0,05 |
| 80 | 208 | -771 | 0,9993 | -0,1 | 0,001 | 0,003 | 0,05 |
| 100 | 208 | -618 | 0,9990 | -0,2 | 0,002 | 0,004 | 0,06 |
| 125 | 207 | -497 | 0,9986 | -0,2 | 0,003 | 0,006 | 0,07 |
| 160 | 206 | -403 | 0,9980 | -0,2 | 0,004 | 0,008 | 0,08 |
| 200 | 204 | -330 | 0,9973 | -0,3 | 0,005 | 0,011 | 0,09 |
| 250 | 201 | -274 | 0,9965 | -0,3 | 0,007 | 0,014 | 0,10 |
| 315 | 196 | -232 | 0,9958 | -0,3 | 0,008 | 0,017 | 0,11 |
| 400 | 190 | -201 | 0,9950 | -0,3 | 0,010 | 0,019 | 0,12 |
| 500 | 181 | -178 | 0,9944 | -0,3 | 0,011 | 0,022 | 0,14 |
| 630 | 169 | -161 | 0,9938 | -0,3 | 0,012 | 0,024 | 0,15 |
| 800 | 155 | -147 | 0,9932 | -0,4 | 0,014 | 0,026 | 0,17 |
| 1000 | 140 | -134 | 0,9926 | -0,4 | 0,015 | 0,029 | 0,19 |
| 1250 | 125 | -122 | 0,9918 | -0,5 | 0,016 | 0,032 | 0,21 |
| 1600 | 110 | -109 | 0,9909 | -0,5 | 0,018 | 0,035 | 0,24 |
| 2000 | 97,9 | -97,5 | 0,9898 | -0,6 | 0,020 | 0,039 | 0,27 |
| 2500 | 87,0 | -86,7 | 0,9885 | -0,7 | 0,023 | 0,044 | 0,30 |
| 3150 | 77,6 | -77,1 | 0,9871 | -0,7 | 0,026 | 0,049 | 0,34 |
| 4000 | 69,2 | -68,6 | 0,9855 | -0,8 | 0,029 | 0,054 | 0,38 |
| 5000 | 61,8 | -61,1 | 0,9838 | -0,9 | 0,032 | 0,061 | 0,43 |
| 6300 | 55,2 | -54,4 | 0,9818 | -1,0 | 0,036 | 0,068 | 0,48 |
| 8000 | 49,3 | -48,4 | 0,9795 | -1,2 | 0,041 | 0,076 | 0,54 |
| 10000 | 44,0 | -43,0 | 0,9770 | -1,3 | 0,045 | 0,084 | 0,60 |
| 12500 | 39,3 | -38,2 | 0,9742 | -1,5 | 0,051 | 0,094 | 0,68 |
| 16000 | 35,2 | -33,9 | 0,9710 | -1,6 | 0,057 | 0,105 | 0,76 |
| 20000 | 31,5 | -30,1 | 0,9674 | -1,8 | 0,064 | 0,117 | 0,85 |

</details>

### `marmol_baldosa` · Mármol o baldosa cerámica vidriada

Uso: suelo, pared. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 10 mm (BRAS: mat_Tiles).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 5,05·10^7 Pa·s/m², φ = 0,0237

Fondo: pared rígida.

Parámetros ajustados: sigma = 5,05·10^7, phi = 0,0237.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,006, máximo 0,010):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,00 | 0,00 | 0,00 | 0,01 | 0,02 | 0,03 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 205 | -16528 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 25 | 205 | -13129 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 31,5 | 205 | -10429 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 40 | 205 | -8284 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 50 | 205 | -6581 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 63 | 205 | -5228 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 80 | 205 | -4153 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 100 | 205 | -3300 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 125 | 205 | -2622 | 0,9999 | -0,0 | 0,000 | 0,000 | 0,05 |
| 160 | 205 | -2084 | 0,9999 | -0,1 | 0,000 | 0,000 | 0,05 |
| 200 | 205 | -1657 | 0,9999 | -0,1 | 0,000 | 0,001 | 0,05 |
| 250 | 205 | -1319 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 315 | 205 | -1050 | 0,9996 | -0,1 | 0,001 | 0,001 | 0,05 |
| 400 | 205 | -838 | 0,9994 | -0,1 | 0,001 | 0,002 | 0,05 |
| 500 | 204 | -670 | 0,9992 | -0,2 | 0,002 | 0,003 | 0,06 |
| 630 | 204 | -537 | 0,9988 | -0,2 | 0,002 | 0,005 | 0,07 |
| 800 | 203 | -434 | 0,9982 | -0,2 | 0,004 | 0,007 | 0,08 |
| 1000 | 201 | -353 | 0,9976 | -0,2 | 0,005 | 0,010 | 0,09 |
| 1250 | 199 | -290 | 0,9968 | -0,3 | 0,006 | 0,013 | 0,10 |
| 1600 | 196 | -243 | 0,9960 | -0,3 | 0,008 | 0,016 | 0,11 |
| 2000 | 191 | -207 | 0,9952 | -0,3 | 0,010 | 0,019 | 0,12 |
| 2500 | 184 | -181 | 0,9945 | -0,3 | 0,011 | 0,021 | 0,14 |
| 3150 | 174 | -161 | 0,9938 | -0,3 | 0,012 | 0,024 | 0,15 |
| 4000 | 162 | -145 | 0,9932 | -0,4 | 0,014 | 0,026 | 0,17 |
| 5000 | 149 | -132 | 0,9925 | -0,4 | 0,015 | 0,029 | 0,19 |
| 6300 | 134 | -120 | 0,9917 | -0,4 | 0,016 | 0,032 | 0,21 |
| 8000 | 120 | -107 | 0,9908 | -0,5 | 0,018 | 0,036 | 0,24 |
| 10000 | 108 | -94,7 | 0,9896 | -0,5 | 0,021 | 0,040 | 0,27 |
| 12500 | 97,4 | -83,2 | 0,9882 | -0,6 | 0,023 | 0,046 | 0,30 |
| 16000 | 88,5 | -72,7 | 0,9866 | -0,6 | 0,027 | 0,052 | 0,34 |
| 20000 | 81,1 | -63,3 | 0,9848 | -0,7 | 0,030 | 0,058 | 0,38 |

</details>

### `linoleo_vinilo` · Linóleo, vinilo o corcho pegado sobre hormigón

Uso: suelo. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 5 mm (BRAS: mat_CR4_linoleum).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 7,35·10^7 Pa·s/m², φ = 0,0930

Fondo: pared rígida.

Parámetros ajustados: sigma = 7,35·10^7, phi = 0,0930.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,013, máximo 0,020):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,00 | 0,01 | 0,02 | 0,02 | 0,03 | 0,04 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 296 | -4212 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 25 | 296 | -3348 | 0,9999 | -0,0 | 0,000 | 0,000 | 0,05 |
| 31,5 | 296 | -2661 | 0,9999 | -0,0 | 0,000 | 0,000 | 0,05 |
| 40 | 296 | -2117 | 0,9999 | -0,1 | 0,000 | 0,001 | 0,05 |
| 50 | 296 | -1686 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 63 | 296 | -1344 | 0,9997 | -0,1 | 0,001 | 0,001 | 0,05 |
| 80 | 295 | -1073 | 0,9995 | -0,1 | 0,001 | 0,002 | 0,05 |
| 100 | 294 | -860 | 0,9993 | -0,1 | 0,001 | 0,003 | 0,05 |
| 125 | 293 | -693 | 0,9990 | -0,1 | 0,002 | 0,004 | 0,05 |
| 160 | 291 | -562 | 0,9985 | -0,2 | 0,003 | 0,006 | 0,05 |
| 200 | 289 | -461 | 0,9980 | -0,2 | 0,004 | 0,008 | 0,05 |
| 250 | 284 | -383 | 0,9975 | -0,2 | 0,005 | 0,010 | 0,05 |
| 315 | 278 | -325 | 0,9970 | -0,2 | 0,006 | 0,012 | 0,05 |
| 400 | 268 | -282 | 0,9965 | -0,2 | 0,007 | 0,014 | 0,05 |
| 500 | 255 | -250 | 0,9960 | -0,2 | 0,008 | 0,016 | 0,05 |
| 630 | 239 | -226 | 0,9956 | -0,2 | 0,009 | 0,017 | 0,05 |
| 800 | 219 | -207 | 0,9952 | -0,3 | 0,010 | 0,019 | 0,05 |
| 1000 | 197 | -189 | 0,9947 | -0,3 | 0,011 | 0,021 | 0,06 |
| 1250 | 175 | -171 | 0,9942 | -0,3 | 0,012 | 0,023 | 0,07 |
| 1600 | 155 | -154 | 0,9935 | -0,4 | 0,013 | 0,025 | 0,08 |
| 2000 | 137 | -137 | 0,9927 | -0,4 | 0,014 | 0,028 | 0,09 |
| 2500 | 122 | -122 | 0,9918 | -0,5 | 0,016 | 0,031 | 0,10 |
| 3150 | 109 | -108 | 0,9908 | -0,5 | 0,018 | 0,035 | 0,11 |
| 4000 | 97,3 | -96,4 | 0,9897 | -0,6 | 0,021 | 0,039 | 0,12 |
| 5000 | 86,8 | -85,8 | 0,9884 | -0,7 | 0,023 | 0,044 | 0,14 |
| 6300 | 77,5 | -76,4 | 0,9870 | -0,7 | 0,026 | 0,049 | 0,15 |
| 8000 | 69,2 | -67,9 | 0,9854 | -0,8 | 0,029 | 0,055 | 0,17 |
| 10000 | 61,8 | -60,4 | 0,9836 | -0,9 | 0,033 | 0,061 | 0,19 |
| 12500 | 55,3 | -53,7 | 0,9816 | -1,0 | 0,037 | 0,069 | 0,21 |
| 16000 | 49,4 | -47,7 | 0,9793 | -1,2 | 0,041 | 0,077 | 0,24 |
| 20000 | 44,3 | -42,3 | 0,9767 | -1,3 | 0,046 | 0,086 | 0,27 |

</details>

### `parquet_pegado` · Parqué pegado sobre hormigón

Uso: suelo. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 5 mm (BRAS: mat_CR4_parquet).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 3,74·10^7 Pa·s/m², φ = 0,288

Fondo: pared rígida.

Parámetros ajustados: sigma = 3,74·10^7, phi = 0,288.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,019, máximo 0,034):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,01 | 0,03 | 0,04 | 0,05 | 0,07 | 0,09 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 151 | -1363 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 25 | 151 | -1084 | 0,9997 | -0,1 | 0,001 | 0,001 | 0,05 |
| 31,5 | 150 | -863 | 0,9996 | -0,1 | 0,001 | 0,002 | 0,05 |
| 40 | 150 | -688 | 0,9994 | -0,2 | 0,001 | 0,002 | 0,05 |
| 50 | 150 | -550 | 0,9991 | -0,2 | 0,002 | 0,004 | 0,05 |
| 63 | 150 | -441 | 0,9986 | -0,2 | 0,003 | 0,006 | 0,05 |
| 80 | 149 | -355 | 0,9980 | -0,3 | 0,004 | 0,008 | 0,05 |
| 100 | 148 | -288 | 0,9972 | -0,3 | 0,006 | 0,011 | 0,05 |
| 125 | 147 | -236 | 0,9962 | -0,4 | 0,008 | 0,015 | 0,05 |
| 160 | 144 | -196 | 0,9951 | -0,4 | 0,010 | 0,019 | 0,05 |
| 200 | 141 | -166 | 0,9941 | -0,4 | 0,012 | 0,023 | 0,05 |
| 250 | 136 | -144 | 0,9931 | -0,4 | 0,014 | 0,027 | 0,05 |
| 315 | 130 | -128 | 0,9922 | -0,4 | 0,016 | 0,030 | 0,05 |
| 400 | 122 | -115 | 0,9914 | -0,5 | 0,017 | 0,033 | 0,05 |
| 500 | 111 | -105 | 0,9906 | -0,5 | 0,019 | 0,036 | 0,05 |
| 630 | 100 | -96,3 | 0,9897 | -0,6 | 0,021 | 0,039 | 0,05 |
| 800 | 89,3 | -87,3 | 0,9886 | -0,6 | 0,023 | 0,043 | 0,05 |
| 1000 | 79,0 | -78,4 | 0,9873 | -0,7 | 0,025 | 0,048 | 0,06 |
| 1250 | 70,0 | -70,0 | 0,9858 | -0,8 | 0,028 | 0,053 | 0,07 |
| 1600 | 62,3 | -62,3 | 0,9841 | -0,9 | 0,032 | 0,060 | 0,08 |
| 2000 | 55,5 | -55,4 | 0,9821 | -1,0 | 0,035 | 0,067 | 0,09 |
| 2500 | 49,5 | -49,3 | 0,9799 | -1,2 | 0,040 | 0,074 | 0,10 |
| 3150 | 44,1 | -43,9 | 0,9775 | -1,3 | 0,044 | 0,083 | 0,11 |
| 4000 | 39,4 | -39,1 | 0,9748 | -1,5 | 0,050 | 0,092 | 0,12 |
| 5000 | 35,1 | -34,9 | 0,9717 | -1,6 | 0,056 | 0,102 | 0,14 |
| 6300 | 31,3 | -31,0 | 0,9683 | -1,8 | 0,062 | 0,113 | 0,15 |
| 8000 | 27,9 | -27,6 | 0,9645 | -2,1 | 0,070 | 0,126 | 0,17 |
| 10000 | 24,9 | -24,6 | 0,9602 | -2,3 | 0,078 | 0,139 | 0,19 |
| 12500 | 22,3 | -21,9 | 0,9553 | -2,6 | 0,087 | 0,154 | 0,21 |
| 16000 | 19,9 | -19,4 | 0,9499 | -2,9 | 0,098 | 0,171 | 0,24 |
| 20000 | 17,8 | -17,3 | 0,9438 | -3,2 | 0,109 | 0,189 | 0,27 |

</details>

### `agua_hielo` · Lámina de agua o hielo

Uso: suelo. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 1 mm (asignada: superficie lisa).

Construcción, desde la sala:

1. Poroso efectivo (JCA simple): 5,0 mm, σ = 5,25·10^7 Pa·s/m², φ = 0,0327

Fondo: pared rígida.

Parámetros ajustados: sigma = 5,25·10^7, phi = 0,0327.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,005, máximo 0,007):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,00 | 0,00 | 0,01 | 0,01 | 0,02 | 0,03 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 213 | -11957 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 25 | 213 | -9498 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 31,5 | 213 | -7545 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 40 | 213 | -5994 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 50 | 213 | -4762 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 63 | 213 | -3783 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 80 | 213 | -3006 | 1,0000 | -0,0 | 0,000 | 0,000 | 0,05 |
| 100 | 213 | -2389 | 0,9999 | -0,0 | 0,000 | 0,000 | 0,05 |
| 125 | 213 | -1900 | 0,9999 | -0,1 | 0,000 | 0,000 | 0,05 |
| 160 | 212 | -1511 | 0,9998 | -0,1 | 0,000 | 0,001 | 0,05 |
| 200 | 212 | -1203 | 0,9997 | -0,1 | 0,001 | 0,001 | 0,05 |
| 250 | 212 | -959 | 0,9996 | -0,1 | 0,001 | 0,002 | 0,05 |
| 315 | 212 | -766 | 0,9993 | -0,1 | 0,001 | 0,003 | 0,05 |
| 400 | 211 | -614 | 0,9990 | -0,2 | 0,002 | 0,004 | 0,05 |
| 500 | 210 | -494 | 0,9985 | -0,2 | 0,003 | 0,006 | 0,05 |
| 630 | 209 | -401 | 0,9980 | -0,2 | 0,004 | 0,008 | 0,05 |
| 800 | 207 | -328 | 0,9973 | -0,2 | 0,005 | 0,011 | 0,05 |
| 1000 | 204 | -273 | 0,9965 | -0,3 | 0,007 | 0,014 | 0,05 |
| 1250 | 200 | -231 | 0,9957 | -0,3 | 0,009 | 0,017 | 0,05 |
| 1600 | 193 | -200 | 0,9950 | -0,3 | 0,010 | 0,019 | 0,05 |
| 2000 | 184 | -177 | 0,9944 | -0,3 | 0,011 | 0,022 | 0,05 |
| 2500 | 172 | -160 | 0,9938 | -0,3 | 0,012 | 0,024 | 0,05 |
| 3150 | 158 | -145 | 0,9932 | -0,4 | 0,014 | 0,026 | 0,05 |
| 4000 | 143 | -132 | 0,9925 | -0,4 | 0,015 | 0,029 | 0,05 |
| 5000 | 128 | -120 | 0,9917 | -0,4 | 0,017 | 0,032 | 0,06 |
| 6300 | 114 | -107 | 0,9907 | -0,5 | 0,019 | 0,036 | 0,07 |
| 8000 | 102 | -94,7 | 0,9895 | -0,6 | 0,021 | 0,040 | 0,08 |
| 10000 | 91,1 | -83,5 | 0,9881 | -0,6 | 0,024 | 0,045 | 0,09 |
| 12500 | 82,2 | -73,5 | 0,9866 | -0,7 | 0,027 | 0,051 | 0,10 |
| 16000 | 74,4 | -64,6 | 0,9848 | -0,8 | 0,030 | 0,058 | 0,11 |
| 20000 | 67,6 | -56,7 | 0,9828 | -0,8 | 0,034 | 0,065 | 0,12 |

</details>

### `placa_yeso_tabique` · Tabique de placa de yeso 12,5 mm a dos caras sobre montantes (cámara 89 mm vacía)

Uso: pared, techo. Confianza: **media**. Masa (9,5 kg/m² por hoja) y cámara supuestas; pérdidas ajustadas; lo transmitido a la sala vecina cuenta como absorbido.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 2 mm (BRAS: mat_CR4_whitePanels).

Construcción, desde la sala:

1. Lámina: masa 9,50 kg/m², r = 4206 Pa·s/m
2. Cámara de aire 89 mm particionada (reacción local)
3. Lámina: masa 9,50 kg/m²

Fondo: aire libre (lo transmitido cuenta como absorbido).
En paralelo (absorción propia de la superficie): Poroso efectivo (JCA simple): 5,0 mm, σ = 3,39·10^7 Pa·s/m², φ = 0,241 sobre pared rígida.

Parámetros ajustados: r = 4206, sigma_s = 3,39·10^7, phi_s = 0,241.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,006, máximo 0,012):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,28 | 0,09 | 0,05 | 0,05 | 0,07 | 0,09 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 11,5 | 5,99 | 0,8720 | 4,1 | 0,240 | 0,362 | 0,05 |
| 25 | 11,7 | 7,80 | 0,8884 | 4,5 | 0,211 | 0,328 | 0,05 |
| 31,5 | 12,1 | 10,4 | 0,9096 | 4,7 | 0,173 | 0,283 | 0,05 |
| 40 | 13,2 | 14,8 | 0,9349 | 4,3 | 0,126 | 0,226 | 0,05 |
| 50 | 17,3 | 24,2 | 0,9618 | 3,1 | 0,075 | 0,166 | 0,05 |
| 63 | 88,8 | 26,9 | 0,9796 | 0,4 | 0,040 | 0,141 | 0,05 |
| 80 | 13,4 | -11,0 | 0,9145 | -4,2 | 0,164 | 0,292 | 0,05 |
| 100 | 10,8 | 3,53 | 0,8459 | 3,2 | 0,284 | 0,404 | 0,05 |
| 125 | 11,1 | 11,3 | 0,9153 | 5,2 | 0,162 | 0,270 | 0,05 |
| 160 | 12,0 | 18,2 | 0,9508 | 4,4 | 0,096 | 0,169 | 0,05 |
| 200 | 13,7 | 25,8 | 0,9683 | 3,5 | 0,062 | 0,113 | 0,05 |
| 250 | 16,9 | 34,7 | 0,9776 | 2,7 | 0,044 | 0,082 | 0,05 |
| 315 | 22,5 | 45,5 | 0,9827 | 2,0 | 0,034 | 0,065 | 0,05 |
| 400 | 32,7 | 58,2 | 0,9854 | 1,5 | 0,029 | 0,055 | 0,05 |
| 500 | 51,1 | 71,4 | 0,9868 | 1,1 | 0,026 | 0,050 | 0,05 |
| 630 | 82,4 | 78,6 | 0,9874 | 0,7 | 0,025 | 0,048 | 0,05 |
| 800 | 124 | 63,9 | 0,9873 | 0,4 | 0,025 | 0,048 | 0,05 |
| 1000 | 147 | 19,1 | 0,9867 | 0,1 | 0,026 | 0,050 | 0,05 |
| 1250 | 135 | -25,0 | 0,9857 | -0,2 | 0,028 | 0,054 | 0,05 |
| 1600 | 107 | -45,6 | 0,9843 | -0,4 | 0,031 | 0,059 | 0,05 |
| 2000 | 85,5 | -49,2 | 0,9826 | -0,6 | 0,035 | 0,065 | 0,05 |
| 2500 | 67,9 | -48,1 | 0,9806 | -0,8 | 0,038 | 0,072 | 0,06 |
| 3150 | 56,0 | -44,3 | 0,9783 | -1,0 | 0,043 | 0,080 | 0,07 |
| 4000 | 47,3 | -40,1 | 0,9757 | -1,2 | 0,048 | 0,089 | 0,08 |
| 5000 | 40,4 | -36,0 | 0,9728 | -1,4 | 0,054 | 0,099 | 0,09 |
| 6300 | 35,1 | -32,1 | 0,9695 | -1,6 | 0,060 | 0,110 | 0,10 |
| 8000 | 30,7 | -28,6 | 0,9658 | -1,9 | 0,067 | 0,122 | 0,11 |
| 10000 | 27,0 | -25,5 | 0,9616 | -2,1 | 0,075 | 0,135 | 0,12 |
| 12500 | 23,9 | -22,7 | 0,9569 | -2,4 | 0,084 | 0,150 | 0,14 |
| 16000 | 21,2 | -20,2 | 0,9517 | -2,7 | 0,094 | 0,166 | 0,15 |
| 20000 | 18,8 | -17,9 | 0,9458 | -3,0 | 0,106 | 0,183 | 0,17 |

</details>

### `contrachapado_rastreles` · Contrachapado 9,5 mm (3/8") sobre rastreles (cámara 50 mm)

Uso: pared. Confianza: **media**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 30 mm (BRAS: mat_CR4_woodPanels).

Construcción, desde la sala:

1. Lámina: masa 5,70 kg/m², r = 9005 Pa·s/m
2. Cámara de aire 50 mm particionada (reacción local)

Fondo: pared rígida.
En paralelo (absorción propia de la superficie): Poroso efectivo (JCA simple): 5,0 mm, σ = 2,05·10^7 Pa·s/m², φ = 0,328 sobre pared rígida.

Parámetros ajustados: r = 9005, sigma_s = 2,05·10^7, phi_s = 0,328.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,014, máximo 0,047):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,28 | 0,21 | 0,12 | 0,09 | 0,10 | 0,13 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 20,1 | -51,0 | 0,9867 | -1,9 | 0,026 | 0,050 | 0,05 |
| 25 | 20,1 | -39,9 | 0,9800 | -2,3 | 0,040 | 0,074 | 0,05 |
| 31,5 | 20,1 | -30,9 | 0,9708 | -2,6 | 0,057 | 0,105 | 0,05 |
| 40 | 20,2 | -23,6 | 0,9589 | -2,8 | 0,080 | 0,143 | 0,05 |
| 50 | 20,3 | -17,5 | 0,9449 | -2,8 | 0,107 | 0,185 | 0,05 |
| 63 | 20,4 | -12,3 | 0,9305 | -2,5 | 0,134 | 0,227 | 0,05 |
| 80 | 20,5 | -7,79 | 0,9183 | -1,9 | 0,157 | 0,260 | 0,05 |
| 100 | 20,8 | -3,71 | 0,9108 | -1,0 | 0,170 | 0,280 | 0,05 |
| 125 | 21,2 | 0,172 | 0,9098 | 0,0 | 0,172 | 0,283 | 0,05 |
| 160 | 21,8 | 4,05 | 0,9152 | 0,9 | 0,162 | 0,269 | 0,06 |
| 200 | 22,9 | 8,10 | 0,9253 | 1,6 | 0,144 | 0,242 | 0,07 |
| 250 | 24,6 | 12,5 | 0,9374 | 1,9 | 0,121 | 0,208 | 0,07 |
| 315 | 27,4 | 17,3 | 0,9492 | 1,9 | 0,099 | 0,174 | 0,08 |
| 400 | 32,0 | 22,5 | 0,9591 | 1,7 | 0,080 | 0,143 | 0,09 |
| 500 | 39,4 | 27,5 | 0,9664 | 1,4 | 0,066 | 0,120 | 0,10 |
| 630 | 51,0 | 30,4 | 0,9715 | 1,0 | 0,056 | 0,103 | 0,12 |
| 800 | 66,5 | 26,9 | 0,9745 | 0,6 | 0,050 | 0,093 | 0,13 |
| 1000 | 79,9 | 12,4 | 0,9759 | 0,2 | 0,048 | 0,089 | 0,15 |
| 1250 | 81,1 | -8,74 | 0,9759 | -0,2 | 0,048 | 0,088 | 0,17 |
| 1600 | 70,3 | -24,1 | 0,9749 | -0,5 | 0,050 | 0,092 | 0,19 |
| 2000 | 56,9 | -30,2 | 0,9729 | -0,8 | 0,053 | 0,098 | 0,21 |
| 2500 | 46,0 | -30,6 | 0,9703 | -1,2 | 0,058 | 0,107 | 0,23 |
| 3150 | 37,8 | -28,8 | 0,9671 | -1,5 | 0,065 | 0,117 | 0,26 |
| 4000 | 31,9 | -26,3 | 0,9634 | -1,8 | 0,072 | 0,129 | 0,29 |
| 5000 | 27,2 | -23,7 | 0,9591 | -2,1 | 0,080 | 0,143 | 0,33 |
| 6300 | 23,5 | -21,3 | 0,9543 | -2,4 | 0,089 | 0,158 | 0,37 |
| 8000 | 20,5 | -19,0 | 0,9489 | -2,8 | 0,100 | 0,174 | 0,42 |
| 10000 | 18,0 | -16,9 | 0,9427 | -3,2 | 0,111 | 0,192 | 0,47 |
| 12500 | 16,0 | -15,0 | 0,9358 | -3,6 | 0,124 | 0,212 | 0,52 |
| 16000 | 14,2 | -13,4 | 0,9281 | -4,0 | 0,139 | 0,233 | 0,59 |
| 20000 | 12,6 | -11,9 | 0,9194 | -4,5 | 0,155 | 0,257 | 0,66 |

</details>

### `suelo_madera_rastreles` · Tarima de madera sobre rastreles (cámara 200 mm)

Uso: suelo, escenario. Confianza: **media**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 5 mm (BRAS: mat_CR4_parquet).

Construcción, desde la sala:

1. Lámina: masa 13,0 kg/m², r = 18894 Pa·s/m, rigidez 6,53·10^6 Pa/m
2. Cámara de aire 200 mm particionada (reacción local)

Fondo: pared rígida.
En paralelo (absorción propia de la superficie): Poroso efectivo (JCA simple): 5,0 mm, σ = 2,77·10^7 Pa·s/m², φ = 0,183 sobre pared rígida.

Parámetros ajustados: r = 18894, s = 6,53·10^6, sigma_s = 2,77·10^7, phi_s = 0,183.

Fuentes: F. A. Everest y K. C. Pohlmann, Master Handbook of Acoustics, apéndice A "Selected absorption coefficients" (datos del Compendium of Materials for Noise Control, Mankovsky y Seikman).

Contraste con la α publicada de F. A. Everest y K. C. Pohlmann (ajuste; error medio 0,012, máximo 0,034):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,15 | 0,11 | 0,07 | 0,06 | 0,06 | 0,09 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 40,8 | -128 | 0,9955 | -0,8 | 0,009 | 0,018 | 0,05 |
| 25 | 40,8 | -100 | 0,9931 | -1,0 | 0,014 | 0,027 | 0,05 |
| 31,5 | 40,9 | -78,1 | 0,9895 | -1,2 | 0,021 | 0,040 | 0,05 |
| 40 | 41,0 | -59,9 | 0,9846 | -1,3 | 0,031 | 0,058 | 0,05 |
| 50 | 41,2 | -44,9 | 0,9780 | -1,4 | 0,043 | 0,081 | 0,05 |
| 63 | 41,5 | -32,2 | 0,9704 | -1,3 | 0,058 | 0,106 | 0,05 |
| 80 | 42,0 | -21,3 | 0,9628 | -1,1 | 0,073 | 0,131 | 0,05 |
| 100 | 42,8 | -11,5 | 0,9574 | -0,7 | 0,083 | 0,148 | 0,05 |
| 125 | 44,1 | -2,42 | 0,9557 | -0,1 | 0,087 | 0,153 | 0,05 |
| 160 | 46,1 | 6,51 | 0,9584 | 0,3 | 0,081 | 0,145 | 0,05 |
| 200 | 49,6 | 15,5 | 0,9639 | 0,7 | 0,071 | 0,128 | 0,05 |
| 250 | 55,2 | 24,8 | 0,9703 | 0,8 | 0,059 | 0,107 | 0,05 |
| 315 | 64,2 | 33,7 | 0,9759 | 0,7 | 0,048 | 0,088 | 0,05 |
| 400 | 78,2 | 40,6 | 0,9801 | 0,6 | 0,039 | 0,074 | 0,05 |
| 500 | 97,5 | 41,8 | 0,9828 | 0,4 | 0,034 | 0,064 | 0,05 |
| 630 | 119 | 31,9 | 0,9845 | 0,2 | 0,031 | 0,059 | 0,05 |
| 800 | 135 | 7,51 | 0,9853 | 0,0 | 0,029 | 0,054 | 0,05 |
| 1000 | 133 | -17,7 | 0,9853 | -0,1 | 0,029 | 0,056 | 0,06 |
| 1250 | 118 | -40,5 | 0,9850 | -0,3 | 0,030 | 0,057 | 0,07 |
| 1600 | 98,3 | -51,4 | 0,9842 | -0,5 | 0,031 | 0,059 | 0,08 |
| 2000 | 80,4 | -53,1 | 0,9828 | -0,7 | 0,034 | 0,064 | 0,09 |
| 2500 | 66,0 | -50,5 | 0,9811 | -0,8 | 0,037 | 0,070 | 0,10 |
| 3150 | 55,4 | -46,1 | 0,9789 | -1,0 | 0,042 | 0,078 | 0,11 |
| 4000 | 47,4 | -41,5 | 0,9764 | -1,2 | 0,047 | 0,086 | 0,12 |
| 5000 | 41,0 | -37,2 | 0,9736 | -1,4 | 0,052 | 0,096 | 0,14 |
| 6300 | 35,9 | -33,2 | 0,9704 | -1,6 | 0,058 | 0,107 | 0,15 |
| 8000 | 31,5 | -29,6 | 0,9668 | -1,8 | 0,065 | 0,118 | 0,17 |
| 10000 | 27,9 | -26,3 | 0,9627 | -2,1 | 0,073 | 0,131 | 0,19 |
| 12500 | 24,8 | -23,4 | 0,9582 | -2,3 | 0,082 | 0,146 | 0,21 |
| 16000 | 22,1 | -20,7 | 0,9530 | -2,6 | 0,092 | 0,162 | 0,24 |
| 20000 | 19,7 | -18,4 | 0,9471 | -2,9 | 0,103 | 0,180 | 0,27 |

</details>

### `vidrio_ventana_4mm` · Ventana de vidrio simple 4 mm

Uso: ventana. Confianza: **media**. Masa del vidrio; rigidez de montaje, pérdidas y absorción de marco y juntas (capa en paralelo) ajustadas; lo que atraviesa la ventana cuenta como absorbido.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 2 mm (BRAS: mat_CR4_windows).

Construcción, desde la sala:

1. Lámina: masa 10,0 kg/m², r = 3436 Pa·s/m, rigidez 9,44·10^6 Pa/m

Fondo: aire libre (lo transmitido cuenta como absorbido).
En paralelo (absorción propia de la superficie): Poroso efectivo (JCA simple): 5,0 mm, σ = 2,64·10^7 Pa·s/m², φ = 0,369 sobre pared rígida.

Parámetros ajustados: r = 3436, s = 9,44·10^6, sigma_s = 2,64·10^7, phi_s = 0,369.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,065, máximo 0,112):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,30 | 0,18 | 0,07 | 0,07 | 0,09 | 0,12 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 9,03 | -153 | 0,9992 | -0,7 | 0,002 | 0,004 | 0,05 |
| 25 | 9,01 | -121 | 0,9988 | -0,9 | 0,002 | 0,006 | 0,05 |
| 31,5 | 8,97 | -94,7 | 0,9980 | -1,2 | 0,004 | 0,010 | 0,05 |
| 40 | 8,92 | -73,6 | 0,9968 | -1,5 | 0,006 | 0,015 | 0,05 |
| 50 | 8,85 | -56,4 | 0,9946 | -2,0 | 0,011 | 0,025 | 0,05 |
| 63 | 8,75 | -42,2 | 0,9906 | -2,6 | 0,019 | 0,042 | 0,05 |
| 80 | 8,64 | -30,1 | 0,9825 | -3,5 | 0,035 | 0,074 | 0,05 |
| 100 | 8,56 | -19,3 | 0,9625 | -5,0 | 0,074 | 0,145 | 0,05 |
| 125 | 8,63 | -9,30 | 0,8985 | -6,6 | 0,193 | 0,316 | 0,05 |
| 160 | 9,13 | 0,711 | 0,8036 | 1,0 | 0,354 | 0,457 | 0,05 |
| 200 | 10,6 | 11,4 | 0,9162 | 5,4 | 0,160 | 0,278 | 0,05 |
| 250 | 14,1 | 23,3 | 0,9628 | 3,6 | 0,073 | 0,143 | 0,05 |
| 315 | 21,4 | 36,7 | 0,9766 | 2,3 | 0,046 | 0,093 | 0,05 |
| 400 | 35,7 | 50,6 | 0,9816 | 1,5 | 0,037 | 0,073 | 0,05 |
| 500 | 61,4 | 59,6 | 0,9834 | 0,9 | 0,033 | 0,065 | 0,05 |
| 630 | 96,2 | 49,7 | 0,9837 | 0,5 | 0,032 | 0,063 | 0,05 |
| 800 | 117 | 14,0 | 0,9832 | 0,1 | 0,033 | 0,064 | 0,05 |
| 1000 | 106 | -21,1 | 0,9821 | -0,2 | 0,036 | 0,068 | 0,05 |
| 1250 | 84,9 | -37,0 | 0,9804 | -0,5 | 0,039 | 0,073 | 0,05 |
| 1600 | 66,6 | -40,3 | 0,9783 | -0,8 | 0,043 | 0,080 | 0,05 |
| 2000 | 53,6 | -38,6 | 0,9757 | -1,0 | 0,048 | 0,089 | 0,05 |
| 2500 | 44,3 | -35,5 | 0,9729 | -1,3 | 0,053 | 0,098 | 0,06 |
| 3150 | 37,4 | -32,1 | 0,9697 | -1,5 | 0,060 | 0,109 | 0,07 |
| 4000 | 32,1 | -28,8 | 0,9661 | -1,8 | 0,067 | 0,121 | 0,08 |
| 5000 | 27,9 | -25,7 | 0,9620 | -2,1 | 0,075 | 0,134 | 0,09 |
| 6300 | 24,4 | -22,9 | 0,9574 | -2,3 | 0,083 | 0,148 | 0,10 |
| 8000 | 21,4 | -20,4 | 0,9523 | -2,7 | 0,093 | 0,164 | 0,11 |
| 10000 | 19,0 | -18,2 | 0,9466 | -3,0 | 0,104 | 0,181 | 0,12 |
| 12500 | 16,8 | -16,2 | 0,9402 | -3,4 | 0,116 | 0,199 | 0,14 |
| 16000 | 14,9 | -14,4 | 0,9330 | -3,8 | 0,130 | 0,220 | 0,15 |
| 20000 | 13,3 | -12,8 | 0,9249 | -4,3 | 0,145 | 0,242 | 0,17 |

</details>

### `vidrio_grueso_6mm` · Luna de vidrio 6 mm de gran tamaño

Uso: ventana. Confianza: **media**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 2 mm (BRAS: mat_CR4_windows).

Construcción, desde la sala:

1. Lámina: masa 15,0 kg/m², r = 7371 Pa·s/m, rigidez 3,08·10^6 Pa/m

Fondo: aire libre (lo transmitido cuenta como absorbido).
En paralelo (absorción propia de la superficie): Poroso efectivo (JCA simple): 5,0 mm, σ = 6,53·10^7 Pa·s/m², φ = 0,0478 sobre pared rígida.

Parámetros ajustados: r = 7371, s = 3,08·10^6, sigma_s = 6,53·10^7, phi_s = 0,0478.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,007, máximo 0,016):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,18 | 0,06 | 0,02 | 0,02 | 0,02 | 0,03 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 18,6 | -54,6 | 0,9889 | -1,9 | 0,022 | 0,046 | 0,05 |
| 25 | 18,6 | -41,3 | 0,9821 | -2,3 | 0,036 | 0,071 | 0,05 |
| 31,5 | 18,6 | -30,2 | 0,9709 | -2,7 | 0,057 | 0,108 | 0,05 |
| 40 | 18,6 | -20,7 | 0,9532 | -3,1 | 0,091 | 0,162 | 0,05 |
| 50 | 18,7 | -12,3 | 0,9281 | -2,8 | 0,139 | 0,228 | 0,05 |
| 63 | 18,8 | -4,55 | 0,9042 | -1,4 | 0,182 | 0,284 | 0,05 |
| 80 | 18,9 | 2,99 | 0,9017 | 0,9 | 0,187 | 0,289 | 0,05 |
| 100 | 19,1 | 10,7 | 0,9235 | 2,6 | 0,147 | 0,240 | 0,05 |
| 125 | 19,4 | 19,2 | 0,9492 | 3,0 | 0,099 | 0,173 | 0,05 |
| 160 | 19,9 | 28,8 | 0,9680 | 2,7 | 0,063 | 0,117 | 0,05 |
| 200 | 21,0 | 40,3 | 0,9799 | 2,2 | 0,040 | 0,078 | 0,05 |
| 250 | 23,0 | 54,6 | 0,9870 | 1,8 | 0,026 | 0,053 | 0,05 |
| 315 | 26,9 | 72,8 | 0,9911 | 1,4 | 0,018 | 0,037 | 0,05 |
| 400 | 34,7 | 96,2 | 0,9934 | 1,1 | 0,013 | 0,028 | 0,05 |
| 500 | 50,5 | 126 | 0,9945 | 0,8 | 0,011 | 0,023 | 0,05 |
| 630 | 81,3 | 161 | 0,9950 | 0,6 | 0,010 | 0,021 | 0,05 |
| 800 | 137 | 192 | 0,9951 | 0,4 | 0,010 | 0,020 | 0,05 |
| 1000 | 223 | 197 | 0,9950 | 0,3 | 0,010 | 0,020 | 0,05 |
| 1250 | 315 | 144 | 0,9948 | 0,1 | 0,010 | 0,021 | 0,05 |
| 1600 | 356 | 38,0 | 0,9945 | 0,0 | 0,011 | 0,022 | 0,05 |
| 2000 | 326 | -57,7 | 0,9941 | -0,1 | 0,012 | 0,023 | 0,05 |
| 2500 | 266 | -107 | 0,9936 | -0,1 | 0,013 | 0,025 | 0,06 |
| 3150 | 211 | -121 | 0,9929 | -0,2 | 0,014 | 0,028 | 0,07 |
| 4000 | 169 | -118 | 0,9921 | -0,3 | 0,016 | 0,031 | 0,08 |
| 5000 | 139 | -109 | 0,9911 | -0,4 | 0,018 | 0,034 | 0,09 |
| 6300 | 118 | -97,7 | 0,9900 | -0,5 | 0,020 | 0,038 | 0,10 |
| 8000 | 101 | -87,3 | 0,9887 | -0,6 | 0,022 | 0,043 | 0,11 |
| 10000 | 88,1 | -77,7 | 0,9873 | -0,6 | 0,025 | 0,048 | 0,12 |
| 12500 | 77,5 | -69,0 | 0,9857 | -0,7 | 0,028 | 0,054 | 0,14 |
| 16000 | 68,7 | -61,1 | 0,9839 | -0,8 | 0,032 | 0,061 | 0,15 |
| 20000 | 61,2 | -54,0 | 0,9818 | -0,9 | 0,036 | 0,068 | 0,17 |

</details>

### `doble_acristalamiento` · Doble acristalamiento 3 + 10 + 3 mm

Uso: ventana. Confianza: **media**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 2 mm (BRAS: mat_CR4_windows).

Construcción, desde la sala:

1. Lámina: masa 7,50 kg/m², r = 167 Pa·s/m, rigidez 4,10·10^6 Pa/m
2. Cámara de aire 10 mm
3. Lámina: masa 7,50 kg/m²

Fondo: aire libre (lo transmitido cuenta como absorbido).
En paralelo (absorción propia de la superficie): Poroso efectivo (JCA simple): 5,0 mm, σ = 7,57·10^6 Pa·s/m², φ = 0,0147 sobre pared rígida.

Parámetros ajustados: r = 167, s = 4,10·10^6, sigma_s = 7,57·10^6, phi_s = 0,0147.

Fuentes: Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik).

Contraste con la α publicada de Tabla de coeficientes de absorción de www.akustik.ua (Datakoustik). (ajuste; error medio 0,012, máximo 0,023):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,15 | 0,03 | 0,05 | 0,02 | 0,01 | 0,02 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,41 | -74,3 | 0,9995 | -1,5 | 0,001 | 0,006 | 0,05 |
| 25 | 1,42 | -56,9 | 0,9991 | -2,0 | 0,002 | 0,009 | 0,05 |
| 31,5 | 1,44 | -42,5 | 0,9984 | -2,7 | 0,003 | 0,015 | 0,05 |
| 40 | 1,47 | -30,3 | 0,9968 | -3,8 | 0,006 | 0,027 | 0,05 |
| 50 | 1,51 | -19,7 | 0,9923 | -5,8 | 0,015 | 0,056 | 0,05 |
| 63 | 1,59 | -9,96 | 0,9695 | -11,2 | 0,060 | 0,170 | 0,05 |
| 80 | 1,73 | -0,386 | 0,2993 | -19,8 | 0,910 | 0,644 | 0,05 |
| 100 | 2,01 | 10,0 | 0,9627 | 10,9 | 0,073 | 0,263 | 0,05 |
| 125 | 2,67 | 23,4 | 0,9904 | 4,8 | 0,019 | 0,077 | 0,05 |
| 160 | 4,96 | 46,5 | 0,9955 | 2,4 | 0,009 | 0,036 | 0,05 |
| 200 | 38,2 | 150 | 0,9968 | 0,7 | 0,006 | 0,021 | 0,05 |
| 250 | 9,55 | -64,4 | 0,9955 | -1,7 | 0,009 | 0,015 | 0,05 |
| 315 | 1,24 | -2,02 | 0,6749 | -41,1 | 0,545 | 0,051 | 0,05 |
| 400 | 0,627 | 22,2 | 0,9975 | 5,2 | 0,005 | 0,070 | 0,05 |
| 500 | 0,589 | 42,2 | 0,9993 | 2,7 | 0,001 | 0,041 | 0,05 |
| 630 | 0,829 | 64,1 | 0,9996 | 1,8 | 0,001 | 0,025 | 0,05 |
| 800 | 1,64 | 92,2 | 0,9996 | 1,2 | 0,001 | 0,018 | 0,05 |
| 1000 | 4,23 | 133 | 0,9995 | 0,9 | 0,001 | 0,012 | 0,05 |
| 1250 | 13,7 | 201 | 0,9993 | 0,6 | 0,001 | 0,008 | 0,05 |
| 1600 | 61,1 | 345 | 0,9990 | 0,3 | 0,002 | 0,009 | 0,05 |
| 2000 | 523 | 657 | 0,9985 | 0,1 | 0,003 | 0,009 | 0,05 |
| 2500 | 592 | -435 | 0,9978 | -0,1 | 0,004 | 0,012 | 0,06 |
| 3150 | 183 | -284 | 0,9968 | -0,3 | 0,006 | 0,017 | 0,07 |
| 4000 | 101 | -183 | 0,9954 | -0,5 | 0,009 | 0,023 | 0,08 |
| 5000 | 71,7 | -127 | 0,9933 | -0,7 | 0,013 | 0,032 | 0,09 |
| 6300 | 57,3 | -90,7 | 0,9901 | -0,9 | 0,020 | 0,044 | 0,10 |
| 8000 | 49,7 | -63,6 | 0,9848 | -1,1 | 0,030 | 0,058 | 0,11 |
| 10000 | 46,2 | -41,2 | 0,9762 | -1,2 | 0,047 | 0,077 | 0,12 |
| 12500 | 46,3 | -21,3 | 0,9650 | -0,9 | 0,069 | 0,096 | 0,14 |
| 16000 | 51,3 | -2,31 | 0,9618 | -0,1 | 0,075 | 0,107 | 0,15 |
| 20000 | 65,8 | 15,5 | 0,9716 | 0,4 | 0,056 | 0,100 | 0,17 |

</details>

## Mobiliario y público

### `butacas_tapizadas_ocupadas` · Butacas tapizadas ocupadas (superficie equivalente)

Uso: patio de butacas. Confianza: **baja**. No es una pared: sirve para un contorno que represente la zona de público.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 500 mm (BRAS: mat_CR4_seating).

Construcción, desde la sala:

1. Poroso (Miki): 132,7 mm, σ = 22498 Pa·s/m²

Fondo: pared rígida.

Parámetros ajustados: d = 0,133, sigma = 22498.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,037, máximo 0,099):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,59 | 0,77 | 0,86 | 0,90 | 0,93 | 0,95 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 2,72 | -16,1 | 0,9798 | -6,9 | 0,040 | 0,072 | 0,09 |
| 25 | 2,64 | -12,9 | 0,9700 | -8,5 | 0,059 | 0,103 | 0,10 |
| 31,5 | 2,56 | -10,3 | 0,9560 | -10,4 | 0,086 | 0,145 | 0,11 |
| 40 | 2,49 | -8,28 | 0,9364 | -12,7 | 0,123 | 0,199 | 0,12 |
| 50 | 2,41 | -6,66 | 0,9098 | -15,2 | 0,172 | 0,266 | 0,14 |
| 63 | 2,34 | -5,37 | 0,8749 | -17,9 | 0,234 | 0,343 | 0,15 |
| 80 | 2,28 | -4,34 | 0,8315 | -20,7 | 0,309 | 0,429 | 0,17 |
| 100 | 2,22 | -3,51 | 0,7803 | -23,3 | 0,391 | 0,516 | 0,19 |
| 125 | 2,17 | -2,86 | 0,7239 | -25,6 | 0,476 | 0,599 | 0,21 |
| 160 | 2,13 | -2,35 | 0,6660 | -27,4 | 0,556 | 0,673 | 0,24 |
| 200 | 2,09 | -1,95 | 0,6113 | -28,5 | 0,626 | 0,734 | 0,27 |
| 250 | 2,05 | -1,65 | 0,5634 | -29,1 | 0,683 | 0,781 | 0,30 |
| 315 | 2,00 | -1,42 | 0,5242 | -29,4 | 0,725 | 0,815 | 0,34 |
| 400 | 1,94 | -1,27 | 0,4928 | -30,2 | 0,757 | 0,839 | 0,38 |
| 500 | 1,84 | -1,15 | 0,4648 | -31,9 | 0,784 | 0,857 | 0,43 |
| 630 | 1,71 | -1,04 | 0,4341 | -34,6 | 0,812 | 0,873 | 0,48 |
| 800 | 1,58 | -0,913 | 0,3954 | -38,0 | 0,844 | 0,890 | 0,54 |
| 1000 | 1,49 | -0,773 | 0,3507 | -40,6 | 0,877 | 0,906 | 0,60 |
| 1250 | 1,43 | -0,654 | 0,3107 | -41,7 | 0,903 | 0,919 | 0,68 |
| 1600 | 1,38 | -0,571 | 0,2803 | -42,9 | 0,921 | 0,928 | 0,76 |
| 2000 | 1,32 | -0,497 | 0,2494 | -45,0 | 0,938 | 0,935 | 0,85 |
| 2500 | 1,28 | -0,426 | 0,2200 | -46,1 | 0,952 | 0,941 | 0,96 |
| 3150 | 1,24 | -0,370 | 0,1945 | -47,5 | 0,962 | 0,946 | 0,99 |
| 4000 | 1,21 | -0,320 | 0,1713 | -48,6 | 0,971 | 0,949 | 0,99 |
| 5000 | 1,18 | -0,276 | 0,1503 | -49,6 | 0,977 | 0,952 | 0,99 |
| 6300 | 1,16 | -0,239 | 0,1316 | -50,5 | 0,983 | 0,955 | 0,99 |
| 8000 | 1,14 | -0,207 | 0,1151 | -51,3 | 0,987 | 0,957 | 0,99 |
| 10000 | 1,12 | -0,179 | 0,1005 | -52,0 | 0,990 | 0,959 | 0,99 |
| 12500 | 1,10 | -0,154 | 0,0876 | -52,6 | 0,992 | 0,962 | 0,99 |
| 16000 | 1,09 | -0,134 | 0,0763 | -53,1 | 0,994 | 0,964 | 0,99 |
| 20000 | 1,08 | -0,115 | 0,0664 | -53,6 | 0,996 | 0,966 | 0,99 |

</details>

### `butacas_tapizadas_vacias` · Butacas tapizadas vacías (superficie equivalente)

Uso: patio de butacas. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 500 mm (BRAS: mat_CR4_seating).

Construcción, desde la sala:

1. Poroso (Miki): 100,2 mm, σ = 44726 Pa·s/m²

Fondo: pared rígida.

Parámetros ajustados: d = 0,100, sigma = 44726.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,067, máximo 0,235):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,48 | 0,65 | 0,76 | 0,85 | 0,91 | 0,94 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 4,44 | -22,0 | 0,9825 | -5,0 | 0,035 | 0,064 | 0,09 |
| 25 | 4,27 | -17,7 | 0,9745 | -6,1 | 0,050 | 0,090 | 0,10 |
| 31,5 | 4,11 | -14,2 | 0,9635 | -7,4 | 0,072 | 0,125 | 0,11 |
| 40 | 3,94 | -11,5 | 0,9485 | -8,9 | 0,100 | 0,168 | 0,12 |
| 50 | 3,78 | -9,36 | 0,9290 | -10,5 | 0,137 | 0,222 | 0,14 |
| 63 | 3,62 | -7,63 | 0,9045 | -12,2 | 0,182 | 0,283 | 0,15 |
| 80 | 3,47 | -6,26 | 0,8749 | -14,0 | 0,234 | 0,350 | 0,17 |
| 100 | 3,32 | -5,17 | 0,8411 | -15,7 | 0,293 | 0,420 | 0,19 |
| 125 | 3,18 | -4,30 | 0,8042 | -17,3 | 0,353 | 0,488 | 0,21 |
| 160 | 3,04 | -3,62 | 0,7660 | -18,8 | 0,413 | 0,551 | 0,24 |
| 200 | 2,89 | -3,08 | 0,7281 | -20,1 | 0,470 | 0,608 | 0,27 |
| 250 | 2,74 | -2,65 | 0,6918 | -21,4 | 0,521 | 0,656 | 0,30 |
| 315 | 2,59 | -2,31 | 0,6572 | -22,7 | 0,568 | 0,698 | 0,34 |
| 400 | 2,42 | -2,04 | 0,6239 | -24,4 | 0,611 | 0,733 | 0,38 |
| 500 | 2,24 | -1,80 | 0,5901 | -26,4 | 0,652 | 0,765 | 0,43 |
| 630 | 2,06 | -1,59 | 0,5537 | -28,8 | 0,693 | 0,795 | 0,48 |
| 800 | 1,90 | -1,38 | 0,5134 | -31,4 | 0,736 | 0,824 | 0,54 |
| 1000 | 1,77 | -1,19 | 0,4699 | -33,9 | 0,779 | 0,850 | 0,60 |
| 1250 | 1,66 | -1,02 | 0,4267 | -36,0 | 0,818 | 0,874 | 0,68 |
| 1600 | 1,58 | -0,881 | 0,3868 | -37,8 | 0,850 | 0,892 | 0,76 |
| 2000 | 1,50 | -0,764 | 0,3494 | -39,8 | 0,878 | 0,907 | 0,85 |
| 2500 | 1,43 | -0,660 | 0,3131 | -41,6 | 0,902 | 0,919 | 0,96 |
| 3150 | 1,37 | -0,571 | 0,2794 | -43,3 | 0,922 | 0,928 | 0,99 |
| 4000 | 1,32 | -0,494 | 0,2483 | -44,8 | 0,938 | 0,936 | 0,99 |
| 5000 | 1,28 | -0,427 | 0,2199 | -46,2 | 0,952 | 0,941 | 0,99 |
| 6300 | 1,24 | -0,369 | 0,1941 | -47,5 | 0,962 | 0,946 | 0,99 |
| 8000 | 1,21 | -0,319 | 0,1708 | -48,6 | 0,971 | 0,949 | 0,99 |
| 10000 | 1,18 | -0,276 | 0,1499 | -49,6 | 0,978 | 0,952 | 0,99 |
| 12500 | 1,16 | -0,238 | 0,1313 | -50,5 | 0,983 | 0,955 | 0,99 |
| 16000 | 1,13 | -0,206 | 0,1148 | -51,3 | 0,987 | 0,957 | 0,99 |
| 20000 | 1,12 | -0,178 | 0,1003 | -52,0 | 0,990 | 0,959 | 0,99 |

</details>

### `butacas_madera_vacias` · Asientos de madera o metal vacíos (superficie equivalente)

Uso: patio de butacas. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 500 mm (BRAS: mat_CR4_seating).

Construcción, desde la sala:

1. Poroso (Miki): 56,2 mm, σ = 124 Pa·s/m²

Fondo: pared rígida.

Parámetros ajustados: d = 0,0562, sigma = 124.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,039, máximo 0,089):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,14 | 0,19 | 0,24 | 0,30 | 0,35 | 0,38 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 3,62 | -43,2 | 0,9962 | -2,6 | 0,008 | 0,046 | 0,09 |
| 25 | 2,77 | -34,8 | 0,9955 | -3,3 | 0,009 | 0,056 | 0,10 |
| 31,5 | 2,09 | -28,0 | 0,9947 | -4,1 | 0,011 | 0,066 | 0,11 |
| 40 | 1,57 | -22,5 | 0,9938 | -5,1 | 0,012 | 0,077 | 0,12 |
| 50 | 1,16 | -18,0 | 0,9929 | -6,3 | 0,014 | 0,089 | 0,14 |
| 63 | 0,857 | -14,4 | 0,9919 | -7,9 | 0,016 | 0,101 | 0,15 |
| 80 | 0,628 | -11,5 | 0,9907 | -9,9 | 0,018 | 0,115 | 0,17 |
| 100 | 0,458 | -9,23 | 0,9894 | -12,3 | 0,021 | 0,129 | 0,19 |
| 125 | 0,334 | -7,36 | 0,9880 | -15,4 | 0,024 | 0,143 | 0,21 |
| 160 | 0,244 | -5,85 | 0,9863 | -19,4 | 0,027 | 0,159 | 0,24 |
| 200 | 0,179 | -4,65 | 0,9843 | -24,3 | 0,031 | 0,174 | 0,27 |
| 250 | 0,132 | -3,67 | 0,9819 | -30,4 | 0,036 | 0,191 | 0,30 |
| 315 | 0,0997 | -2,88 | 0,9788 | -38,2 | 0,042 | 0,208 | 0,34 |
| 400 | 0,0770 | -2,24 | 0,9748 | -48,0 | 0,050 | 0,225 | 0,38 |
| 500 | 0,0617 | -1,72 | 0,9692 | -60,4 | 0,061 | 0,244 | 0,43 |
| 630 | 0,0519 | -1,28 | 0,9614 | -75,9 | 0,076 | 0,262 | 0,48 |
| 800 | 0,0464 | -0,906 | 0,9503 | -95,6 | 0,097 | 0,282 | 0,54 |
| 1000 | 0,0447 | -0,572 | 0,9349 | -120,4 | 0,126 | 0,301 | 0,60 |
| 1250 | 0,0473 | -0,252 | 0,9149 | -151,7 | 0,163 | 0,321 | 0,68 |
| 1600 | 0,0574 | 0,0962 | 0,8924 | 169,0 | 0,204 | 0,339 | 0,76 |
| 2000 | 0,0899 | 0,577 | 0,8738 | 119,7 | 0,236 | 0,353 | 0,85 |
| 2500 | 0,293 | 1,75 | 0,8677 | 58,4 | 0,247 | 0,362 | 0,96 |
| 3150 | 2,31 | -5,30 | 0,8734 | -18,1 | 0,237 | 0,366 | 0,99 |
| 4000 | 0,101 | -0,636 | 0,8664 | -114,7 | 0,249 | 0,377 | 0,99 |
| 5000 | 0,115 | 0,543 | 0,8375 | 122,5 | 0,299 | 0,405 | 0,99 |
| 6300 | 1,15 | -3,28 | 0,8371 | -30,6 | 0,299 | 0,435 | 0,99 |
| 8000 | 0,119 | 0,400 | 0,8135 | 135,9 | 0,338 | 0,466 | 0,99 |
| 10000 | 0,163 | -0,731 | 0,8086 | -106,7 | 0,346 | 0,498 | 0,99 |
| 12500 | 0,557 | -1,88 | 0,7918 | -52,8 | 0,373 | 0,531 | 0,99 |
| 16000 | 0,315 | -1,19 | 0,7745 | -77,8 | 0,400 | 0,562 | 0,99 |
| 20000 | 0,148 | 0,195 | 0,7504 | 157,5 | 0,437 | 0,593 | 0,99 |

</details>

### `bancos_madera_ocupados` · Bancos de madera ocupados (superficie equivalente)

Uso: patio de butacas. Confianza: **baja**.

Clase de fase: `ajustado` (≈ 12,7° medidos en tubo). Profundidad característica: 500 mm (BRAS: mat_CR4_seating).

Construcción, desde la sala:

1. Poroso (Miki): 155,5 mm, σ = 43266 Pa·s/m²

Fondo: pared rígida.

Parámetros ajustados: d = 0,156, sigma = 43266.

Fuentes: E. Sengpiel, tabla de coeficientes de absorción por material, sengpielaudio.com/calculator-RT60Coeff.htm.

Contraste con la α publicada de E. Sengpiel (ajuste; error medio 0,031, máximo 0,076):

| Octava (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---:|---:|---:|---:|---:|---:|
| α modelo | 0,52 | 0,65 | 0,76 | 0,85 | 0,91 | 0,94 |

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 6,41 | -15,9 | 0,9572 | -6,2 | 0,084 | 0,145 | 0,09 |
| 25 | 6,07 | -13,0 | 0,9432 | -7,2 | 0,110 | 0,186 | 0,10 |
| 31,5 | 5,73 | -10,8 | 0,9264 | -8,3 | 0,142 | 0,232 | 0,11 |
| 40 | 5,40 | -9,00 | 0,9071 | -9,4 | 0,177 | 0,281 | 0,12 |
| 50 | 5,07 | -7,56 | 0,8857 | -10,5 | 0,216 | 0,332 | 0,14 |
| 63 | 4,74 | -6,42 | 0,8627 | -11,6 | 0,256 | 0,382 | 0,15 |
| 80 | 4,41 | -5,50 | 0,8387 | -12,7 | 0,297 | 0,431 | 0,17 |
| 100 | 4,09 | -4,75 | 0,8138 | -13,9 | 0,338 | 0,478 | 0,19 |
| 125 | 3,76 | -4,13 | 0,7882 | -15,3 | 0,379 | 0,522 | 0,21 |
| 160 | 3,44 | -3,61 | 0,7614 | -16,8 | 0,420 | 0,565 | 0,24 |
| 200 | 3,13 | -3,16 | 0,7328 | -18,6 | 0,463 | 0,606 | 0,27 |
| 250 | 2,84 | -2,76 | 0,7015 | -20,6 | 0,508 | 0,647 | 0,30 |
| 315 | 2,58 | -2,40 | 0,6669 | -22,8 | 0,555 | 0,687 | 0,34 |
| 400 | 2,36 | -2,08 | 0,6288 | -25,1 | 0,605 | 0,727 | 0,38 |
| 500 | 2,17 | -1,79 | 0,5881 | -27,4 | 0,654 | 0,765 | 0,43 |
| 630 | 2,01 | -1,55 | 0,5461 | -29,6 | 0,702 | 0,799 | 0,48 |
| 800 | 1,88 | -1,34 | 0,5041 | -31,8 | 0,746 | 0,829 | 0,54 |
| 1000 | 1,76 | -1,16 | 0,4625 | -34,0 | 0,786 | 0,855 | 0,60 |
| 1250 | 1,65 | -1,00 | 0,4215 | -36,2 | 0,822 | 0,877 | 0,68 |
| 1600 | 1,57 | -0,865 | 0,3817 | -38,2 | 0,854 | 0,894 | 0,76 |
| 2000 | 1,49 | -0,748 | 0,3438 | -40,1 | 0,882 | 0,909 | 0,85 |
| 2500 | 1,42 | -0,647 | 0,3081 | -41,9 | 0,905 | 0,920 | 0,96 |
| 3150 | 1,37 | -0,559 | 0,2748 | -43,5 | 0,924 | 0,929 | 0,99 |
| 4000 | 1,32 | -0,483 | 0,2441 | -45,0 | 0,940 | 0,936 | 0,99 |
| 5000 | 1,27 | -0,418 | 0,2160 | -46,4 | 0,953 | 0,942 | 0,99 |
| 6300 | 1,24 | -0,361 | 0,1906 | -47,6 | 0,964 | 0,946 | 0,99 |
| 8000 | 1,20 | -0,312 | 0,1676 | -48,7 | 0,972 | 0,950 | 0,99 |
| 10000 | 1,18 | -0,270 | 0,1471 | -49,7 | 0,978 | 0,953 | 0,99 |
| 12500 | 1,15 | -0,233 | 0,1288 | -50,6 | 0,983 | 0,955 | 0,99 |
| 16000 | 1,13 | -0,202 | 0,1126 | -51,4 | 0,987 | 0,957 | 0,99 |
| 20000 | 1,11 | -0,175 | 0,0983 | -52,1 | 0,990 | 0,960 | 0,99 |

</details>

## Referencia

### `rigido_ideal` · Superficie rígida ideal

Uso: control. Confianza: **alta**. ζ → ∞, R = 1. Para pruebas del motor.

Clase de fase: `referencia` (≈ 0,0° medidos en tubo). Profundidad característica: 0 mm (ideal).

Superficie ideal: ζ → ∞, R = 1.

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 25 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 31,5 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 40 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 50 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 63 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 80 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 100 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 125 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 160 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 200 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 250 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 315 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 400 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 500 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 630 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 800 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 1000 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 1250 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 1600 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 2000 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 2500 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 3150 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 4000 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 5000 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 6300 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 8000 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 10000 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 12500 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 16000 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |
| 20000 | 1,00·10^9 | 0 | 1,0000 | 0,0 | 0,000 | 0,000 | 0,00 |

</details>

### `absorbente_ideal` · Absorbente ideal adaptado (ζ = 1)

Uso: control. Confianza: **alta**. R = 0 en incidencia normal; con reacción local la α estadística vale 8(1,5 − 2 ln 2) = 0,910.

Clase de fase: `referencia` (≈ 0,0° medidos en tubo). Profundidad característica: 0 mm (ideal).

Superficie ideal: ζ = 1, R0 = 0.

<details><summary>Respuesta por tercio de octava</summary>

| f (Hz) | Re ζ | Im ζ | \|R0\| | ∠R0 (°) | α0 | α est (banda) | s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 25 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 31,5 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 40 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 50 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 63 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 80 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 100 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 125 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 160 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 200 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 250 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 315 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 400 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 500 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 630 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 800 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 1000 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 1250 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 1600 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 2000 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 2500 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 3150 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 4000 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 5000 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 6300 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 8000 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 10000 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 12500 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 16000 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |
| 20000 | 1,00 | 0 | 0,0000 | 0,0 | 1,000 | 0,910 | 0,00 |

</details>
