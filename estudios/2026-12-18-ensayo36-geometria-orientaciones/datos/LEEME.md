# Datos del ensayo 36 (no se suben al repositorio)

Todos son de BRAS, *Benchmark for Room Acoustical Simulation* (Aspöck, Brinkmann, Ackermann, Weinzierl y Vorländer; RWTH Aachen y TU Berlín; DepositOnce). Se tomaron de la copia local de Darri en `E:\Dreamarri datos\bras`, de solo lectura.

| Archivo | Uso |
|---|---|
| `CR1 …/Geometry/rooms/CR1_DoorAngle1.skp` | Geometría de CR1 (laboratorio y cámara reverberante) |
| `CR1_RIRs_DoorAngle1_Genelec8020c.sofa`, `CR1_RIRs_DoorAngle3_Genelec8020c.sofa` | Respuestas de CR1: 4 orientaciones × 2 micrófonos × 2 altavoces, dos aperturas de puerta |
| `CR4 …/Geometry/CR4_RIR_Genelec8020c.skp` | Geometría de CR4 (auditorio) |
| `CR4 …/RIRs/CR4_RIRs_Genelec8020c.sofa` | Respuestas de CR4: 4 orientaciones × 5 micrófonos × 2 altavoces |
| `3 Surface descriptions/_csv/initial_estimates/mat_CR1_*.csv` | Absorción de CR1 (estimación inicial) |
| `3 Surface descriptions/_csv/fitted_estimates/mat_CR4_*.csv` | Absorción de CR4 (estimación ajustada; la inicial no está en la copia local) |
| `BRAS-8020-RS5.npz` | Directividad anecoica del 8020c: meridianos a 1° y parches (subconjunto preparado en el laboratorio) |

CR2 y CR3 no se han abierto: están reservadas como prueba ciega.

Para reproducir: deja la carpeta `bras` dentro de `datos/` (o indica su ruta con la variable de entorno `BRAS`), copia aquí las dos SOFA de CR1 y `BRAS-8020-RS5.npz`, y ejecuta desde `experimentos/`: `python a_orientaciones.py CR1`, `python a_orientaciones.py CR4`, `python b_resumen.py 0.9`, `python c_parches_y_tiempos.py`.
