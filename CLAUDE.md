# Contexto para trabajar en este repositorio

- Dreamarri construye una escena acústica ficticia y la modela en 3D: geometría, materiales, altavoz y oyente. Con ella obtiene una IR decente. El desplazamiento posterior por el entorno 3D sigue abierto a revisión. Manda el menor margen de error.
- Prueba que importa: **D**, predecir un diseño nuevo sin ninguna IR de esa sala. Ajustar a una IR conocida (R), calibrar (C) o interpolar (I) solo sirve para diagnosticar.
- Estado y frentes abiertos: [estudios/2026-12-18-mapa-frentes-g2](estudios/2026-12-18-mapa-frentes-g2/README.md).
- Orden de investigación de G2:
  1. Directividad completa por armónicos esféricos.
  2. Retardo fraccionario variable del directo.
  3. Movimiento de cada reflexión temprana con su fase.
  4. Convolución dinámica de la cola.
  5. Micrófonos virtuales y mapas 3D.
  6. Validación conjunta y rendimiento.
- Objetivos principales:
  - Emisión del altavoz: centro acústico y sincronización.
  - Impedancia compleja: fase real de los materiales a partir de medidas independientes.
  - Síntesis desde cero: pérdidas por trayectoria sin calibrar con la IR destino.
- Las carpetas del PC de Darri («Motor 2 privado», «Archivo experimental G2», «Dreamarri consolidada», «Dreamarri datos») solo se leen, nunca se modifican.
- El repositorio es público: aquí van resúmenes y código propio de estudios. No se suben archivos del laboratorio privado ni datos de terceros.
- Responder a Darri en español.
