# Datos del ensayo 35 (no se suben al repositorio)

Todos son de BRAS, *Benchmark for Room Acoustical Simulation* (TU Berlin, DepositOnce, CC BY 4.0). Se tomaron de la copia local de Darri, de solo lectura.

| Archivo | Origen | Uso |
|---|---|---|
| `CR1_RIRs_DoorAngle1_Genelec8020c.sofa` | BRAS · escena CR1 · RIRs | Prueba A y B, con la puerta casi cerrada |
| `CR1_RIRs_DoorAngle3_Genelec8020c.sofa` | BRAS · escena CR1 · RIRs | Repetición (A) y sala acoplada (B) |
| `mat_CR1*.txt/csv` | BRAS · CR1 · «initial estimates» de materiales | Coeficientes de absorción para la prueba D |
| `CR1_plano.pdf`, `CR1_simplificaciones.pdf` | BRAS · documentación de CR1 | Volumen, superficies y posiciones |
| `BRAS-8020-RS5.npz` | Subconjunto del 8020c (meridianos) preparado en el ensayo 34 | Directividad del altavoz |

Metadatos SOFA:

- Emisores: LS1 (1,5; −2,225; 1,239) y LS2 (−1,77; −2,28; 1,189) m.
- Receptores: MP3 (−1,205; 0,68; 1,235) y MP4 (−4,35; 0,695; 1,235) m.
- Cuatro orientaciones del altavoz por giro en el plano horizontal.
- 44,1 kHz.

Para reproducir el ensayo, coloca los archivos en `datos/` y ejecuta `python experimentos/a_cr1_suelo.py` y `python experimentos/b_cola_fdn.py`.
