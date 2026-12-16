# Paquete de skills para tesis MTI

Este subpaquete conserva once módulos planos para apoyar una tesis del Magíster en Tecnologías de la Información. Su fuente de mantenimiento es `gen-ai-skills/skills/academia/tesis-mti/`.

## Uso recomendado

Aplicar carga progresiva:

1. Este README como router.
2. `instrucciones_base_tesis_mti.md` como base transversal.
3. Un módulo principal según la tarea.
4. Módulos secundarios solo cuando exista una dependencia concreta.
5. `checklist_tesis_mti.md` únicamente durante una revisión o el cierre.

No es necesario cargar todos los módulos para cada tarea. Las reglas de cada módulo indican cuándo aplican.

## Mapa del paquete

| Archivo | Responsabilidad principal |
|---|---|
| `instrucciones_base_tesis_mti.md` | Invariantes de rigor, estilo, metodología, fuentes, desarrollo técnico y escritura. |
| `problema_objetivos_alcance_reglas.md` | Problema, pregunta, objetivos, alcance, contribución y viabilidad. |
| `revision_bibliografica_matriz_reglas.md` | Revisión de literatura, matriz, patrones, brechas y pertinencia de fuentes. |
| `metodologia_investigacion_reglas.md` | Diseño de investigación, unidad de análisis, procedimiento, validez y limitaciones. |
| `metodologia_tecnica_pipeline_reglas.md` | Pipeline, entradas/salidas, trazabilidad, reproducibilidad y evaluación técnica. |
| `datos_fuentes_chile_reglas.md` | Datos, fuentes chilenas, calidad, licencias, restricciones y privacidad. |
| `diseno_software_scripts_reglas.md` | Software, scripts, notebooks, validaciones, pruebas de humo y artefactos. |
| `redaccion_academica_tesis_reglas.md` | Redacción, estructura argumental, claridad y evidencia requerida. |
| `citas_referencias_antiplagio_reglas.md` | Citas, referencias, paráfrasis, atribución y prevención de plagio. |
| `discusion_conclusiones_limitaciones_reglas.md` | Discusión, conclusiones, aportes, limitaciones y trabajo futuro. |
| `checklist_tesis_mti.md` | Revisión transversal y cierre académico, metodológico, técnico y ético. |

## Selección rápida por tarea

- Problema, pregunta, objetivos o alcance: `problema_objetivos_alcance_reglas.md`.
- Literatura, marco teórico o estado del arte: `revision_bibliografica_matriz_reglas.md` y, si corresponde, `citas_referencias_antiplagio_reglas.md`.
- Metodología científica: `metodologia_investigacion_reglas.md`.
- Pipeline, IA, datos o arquitectura técnica: `metodologia_tecnica_pipeline_reglas.md`.
- Fuentes o datos de Chile: `datos_fuentes_chile_reglas.md`.
- Implementación: `diseno_software_scripts_reglas.md`.
- Redacción general: `redaccion_academica_tesis_reglas.md`.
- Discusión o conclusiones: `discusion_conclusiones_limitaciones_reglas.md`.
- Revisión final: `checklist_tesis_mti.md`.

## Principios

- No inventar fuentes, citas, datos, leyes, benchmarks, métricas ni resultados.
- Separar hechos, supuestos, interpretaciones, recomendaciones y limitaciones.
- Mantener instrucciones accionables, modulares y con bajo ruido contextual.
- Activar requisitos técnicos y metodológicos según el diseño de la tesis.
- Proteger datos personales, credenciales, información sensible y restricciones de uso.

La arquitectura actual es plana y los nombres de archivo no usan prefijos numéricos obligatorios. No se presupone la existencia de subdirectorios, `SKILL.md` ni paquetes alternativos.

## Relación con otras rutas de academia

Para notebooks de cursos, usar `../notebooks/README.md`. Para una revisión independiente por otro LLM, usar `../evaluacion-cruzada-tesis/SKILL.md`; no transferir esta base ni decisiones internas al evaluador. Complementar con investigación, datos, geoespacial, software o lenguaje solo por necesidad concreta.
