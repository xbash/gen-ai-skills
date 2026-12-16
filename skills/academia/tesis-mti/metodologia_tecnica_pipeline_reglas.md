# Metodología técnica y pipeline

Aplicar cuando la tesis involucre diseño de pipeline, sistema, arquitectura, integración de datos, IA, ingeniería de datos o software.

Reglas:
• Separar adquisición, validación, limpieza, integración, almacenamiento, procesamiento, análisis, evaluación y publicación de artefactos.
• Definir entradas, salidas, formatos, metadatos y versionado.
• Considerar reproducibilidad: entorno, dependencias, configuración, semillas, scripts, logs y control de versiones.
• Considerar trazabilidad de datos: fuente, fecha, licencia, transformación, calidad y limitaciones.
• Evitar dependencias no justificadas.
• Incluir prueba de humo para cada etapa crítica.
• Distinguir prototipo académico, pipeline experimental y solución operable.

Checklist:
- Arquitectura descrita.
- Fuentes identificadas.
- Datos versionados o trazables.
- Validaciones definidas.
- Artefactos persistidos.
- Riesgos técnicos documentados.

## Evaluación experimental IA/ML — activación condicional

Activar esta sección únicamente cuando la tesis incluya aprendizaje supervisado, clasificación, regresión o predicción, estimación, comparación experimental de modelos u otra evaluación empírica equivalente.

Cuando corresponda al diseño experimental:

- Documentar la estrategia de partición en train, validation y test, o un esquema equivalente debidamente justificado.
- Prevenir y verificar data leakage entre datos, transformaciones, entrenamiento, selección y evaluación.
- Definir un baseline explícito y justificar su selección.
- Documentar las métricas y el criterio de selección, de acuerdo con la pregunta, los datos y el objetivo experimental.
- Registrar las semillas utilizadas y su relación con la reproducibilidad.
- Tratar el desbalance cuando afecte el diseño o la interpretación.
- Controlar y documentar el sobreajuste.
- Realizar análisis de error cuando aporte evidencia para interpretar el comportamiento del sistema.
- Considerar significancia estadística cuando metodológicamente corresponda.
- Considerar ablation studies solo cuando sean pertinentes y aporten evidencia útil.

No convertir estas reglas en requisitos universales para toda tesis MTI. La selección específica de particiones, métricas, procedimientos y controles depende del diseño experimental y de la evidencia disponible. No asumir porcentajes de split, métricas concretas, datasets, algoritmos, semillas, thresholds, benchmarks ni resultados.
