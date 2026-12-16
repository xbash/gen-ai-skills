# Paquete de skills para tesis MTI

Este proyecto contiene un paquete funcional plano para apoyar una tesis del Magíster en Tecnologías de la Información. El directorio completo `skills/` constituye el paquete; no se organiza mediante subdirectorios por dominio.

## Uso recomendado

Aplicar carga progresiva:

1. Este README como router.
2. `skills/instrucciones_base_tesis_mti.md` como base transversal.
3. Un módulo principal según la tarea.
4. Módulos secundarios solo cuando exista una dependencia concreta.
5. `skills/checklist_tesis_mti.md` únicamente durante una revisión o el cierre.

No es necesario cargar todos los módulos para cada tarea. Las reglas de cada módulo indican cuándo aplican.

## Mapa del paquete

| Archivo | Responsabilidad principal |
|---|---|
| `skills/instrucciones_base_tesis_mti.md` | Invariantes de rigor, estilo, metodología, fuentes, desarrollo técnico y escritura. |
| `skills/problema_objetivos_alcance_reglas.md` | Problema, pregunta, objetivos, alcance, contribución y viabilidad. |
| `skills/revision_bibliografica_matriz_reglas.md` | Revisión de literatura, matriz, patrones, brechas y pertinencia de fuentes. |
| `skills/metodologia_investigacion_reglas.md` | Diseño de investigación, unidad de análisis, procedimiento, validez y limitaciones. |
| `skills/metodologia_tecnica_pipeline_reglas.md` | Pipeline, entradas/salidas, trazabilidad, reproducibilidad y evaluación técnica. |
| `skills/datos_fuentes_chile_reglas.md` | Datos, fuentes chilenas, calidad, licencias, restricciones y privacidad. |
| `skills/diseno_software_scripts_reglas.md` | Software, scripts, notebooks, validaciones, pruebas de humo y artefactos. |
| `skills/redaccion_academica_tesis_reglas.md` | Redacción, estructura argumental, claridad y evidencia requerida. |
| `skills/citas_referencias_antiplagio_reglas.md` | Citas, referencias, paráfrasis, atribución y prevención de plagio. |
| `skills/discusion_conclusiones_limitaciones_reglas.md` | Discusión, conclusiones, aportes, limitaciones y trabajo futuro. |
| `skills/checklist_tesis_mti.md` | Revisión transversal y cierre académico, metodológico, técnico y ético. |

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
