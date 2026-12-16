# Auditoría funcional y arquitectónica — tesis MTI

Fecha: 2026-09-13
Dominio lógico: `tesis-mti`
Alcance auditado: `skills/` completo (paquete plano), `README.md`, `CONTRIBUTING.md` y `CHANGELOG.md` como contexto de estructura y routing.

## Límite de evidencia

Esta es una auditoría estática de las instrucciones vigentes. No se ejecutaron tareas reales de tesis, experimentos, código ni validaciones con LLM. Por ello, confirma cobertura normativa y fronteras declaradas, no eficacia práctica ni calidad de resultados.

Los nombres actuales de los archivos no contienen prefijos numéricos. Las referencias a la anterior secuencia 00–10 se interpretan por responsabilidad, no por el nombre de archivo.

## Decisión de auditoría

| Decisión | Resultado | Fundamento verificable |
|---|---|---|
| ESTADO_AUDITORIA | REQUIERE_AJUSTES_PRIORITARIOS | Hay dos P1 de routing y rigor experimental condicional. |
| COBERTURA | PARCIALMENTE_SUFFICIENTE | Cubre el ciclo general de una tesis; no operacionaliza los controles experimentales cuando la tesis usa IA/ML. |
| SOBRECARGA_BASE | SI_P2 | `instrucciones_base_tesis_mti.md` repite reglas especializadas sobre citas, metodología, código y escritura. |
| REDUNDANCIA | SOLAPAMIENTOS_JUSTIFICADOS_CON_REPETICION_BASE | Las parejas especializadas tienen fronteras distinguibles; la repetición más extensa está entre la base y dichos módulos. |
| SOBREFRAGMENTACION | NO | Los diez temas más el checklist representan responsabilidades activables distintas. |
| SUBFRAGMENTACION | SI_CONDICIONAL_P1 | Falta una especificación operativa de evaluación experimental para tareas IA/ML declaradas dentro del alcance. |
| ROUTING | AMBIGUO_P1 | El README prescribe `skills/<dominio>/`, `00_*` y `pack-chatgpt/`, mientras el paquete real es `skills/` plano y usa nombres sin prefijos. |
| CARGA_PROGRESIVA | VIABLE_PERO_NO_DOCUMENTADA_P1 | Los triggers de cada módulo permiten carga progresiva, pero falta un router aplicable al paquete actual. |
| REPRODUCIBILIDAD | PARCIAL | Base, pipeline y software cubren versiones, semillas, configuración, artefactos, logs y entorno; faltan reglas operativas sobre particiones, leakage y protocolo de resultados para IA/ML. |
| RIGOR_METODOLOGICO | PARCIALMENTE_ADECUADO | Problema, objetivos, validez y limitaciones están cubiertos; faltan controles experimentales condicionados por tipo de estudio. |
| RIESGOS_ETICOS_PRIVACIDAD | ADECUADO_A_NIVEL_GENERAL | Datos, base, software y checklist cubren privacidad, restricciones, fuentes verificables y no invención; fairness y regulación solo pueden exigirse cuando el caso las haga pertinentes. |
| SKILLS_FALTANTES | NO_UNIVERSALES; COBERTURA_CONDICIONAL_P1 | No se justifica crear skills por defecto. Se requiere resolver la cobertura de experimentación IA/ML en un módulo existente o mediante una decisión posterior fundada. |
| FUSIONES_REQUERIDAS | NO | No se demuestra una duplicación perjudicial entre módulos especializados. |
| SEPARACIONES_REQUERIDAS | NO | La evidencia no justifica dividir el paquete. |
| MODULOS_CONDICIONALES | `datos_*`, `metodologia_tecnica_*`, `diseno_software_*`, `citas_*`, `discusion_*` | Sus propios triggers los limitan a datos/contexto Chile, pipeline/IA, implementación, atribución e instancia final, respectivamente. |
| ARQUITECTURA | PLANA_MANTENER_CON_ROUTING | Es apropiada para once Markdown compactos sin recursos, scripts, ejemplos ni templates propios bajo `skills/`. |
| SUBDIRECTORIOS | NO_REQUERIDOS | No hay beneficio verificable actual de encapsulación o recursos propios. |
| SKILL_MD | NO_REQUERIDO | No hay evidencia de que el envoltorio mejore el funcionamiento del paquete plano. |

## Cobertura funcional

La formulación de problema, pregunta, objetivos, alcance y criterio de éxito está cubierta por `problema_objetivos_alcance_reglas.md`. La hipótesis no aparece como requisito universal, lo que es apropiado para tesis aplicadas, exploratorias, de artefacto o estudio de caso; debe tratarse como condicional al diseño de investigación.

La revisión, matriz de literatura, marco teórico y atribución están cubiertos entre `revision_bibliografica_matriz_reglas.md`, `citas_referencias_antiplagio_reglas.md` y las reglas transversales de la base. Metodología, unidad de análisis, criterios de evaluación, validez y limitaciones están cubiertos por `metodologia_investigacion_reglas.md`.

Datos, fuentes chilenas, calidad, licencia, restricciones, trazabilidad y privacidad están cubiertos por `datos_fuentes_chile_reglas.md`. El pipeline cubre entradas/salidas, adquisición, validación, limpieza, integración, versionado, semillas, configuración, dependencias, logs, artefactos y prueba de humo. El diseño de software cubre la implementación, validaciones, manejo de errores, entorno y persistencia de resultados. La redacción, citas, integridad académica, discusión, conclusiones, limitaciones y cierre están cubiertos por sus módulos y el checklist.

Para tesis IA/ML, la cobertura no es todavía suficiente: el paquete menciona métricas, baseline, semillas y evaluación, pero no fija cómo definir o justificar particiones train/validation/test, prevenir leakage, escoger/comparar baselines, tratar desbalance y sobreajuste, realizar análisis de error ni usar significancia/ablations cuando sean pertinentes. No se trata de imponerlos a toda tesis MTI: deben quedar activados solo si hay aprendizaje estadístico, predicción, clasificación, estimación o comparación experimental.

## Fronteras entre módulos

| Módulos | Dictamen | Frontera y ajuste necesario |
|---|---|---|
| Metodología de investigación vs metodología técnica/pipeline | SOLAPAMIENTO_JUSTIFICADO | El primero define diseño científico, unidad de análisis, validez y criterios; el segundo diseña el proceso técnico. La base repite parte de ambos; no se justifica fusionarlos. |
| Pipeline vs datos/fuentes Chile | SOLAPAMIENTO_JUSTIFICADO | Datos decide fuente, licencia, cobertura, calidad y restricciones; pipeline transforma e integra. Trazabilidad/versionado ocurre en ambos con fines distintos. Falta un control explícito de leakage en la ruta experimental. |
| Pipeline vs diseño de software/scripts | SOLAPAMIENTO_JUSTIFICADO | Pipeline describe etapas y artefactos; software describe implementación, validación de entradas, errores y entorno. `diseno_software_*` debe cargarse solo al implementar. |
| Redacción vs citas/referencias | SOLAPAMIENTO_JUSTIFICADO | Redacción gestiona argumento y evidencia requerida; citas gestiona atribución, referencia y riesgo de plagio. La regla de no añadir citas sin respaldo es transversal y no exige fusión. |
| Redacción vs discusión/conclusiones | SOLAPAMIENTO_JUSTIFICADO | Redacción se activa en cualquier sección; discusión define una secuencia final propia: resultados, literatura, implicancias, limitaciones y futuro. Mantiene independencia. |
| Base vs resto | SOBRECARGA_BASE_P2 | La base contiene invariantes útiles (veracidad, prudencia, estilo) y también reglas de implementación, matrices y formatos específicos que ya tienen módulo. Una futura compactación debe conservar las invariantes y delegar procedimientos. |

## Política de carga progresiva recomendada

La política adecuada, una vez corregido el routing, es: router del paquete + `instrucciones_base_tesis_mti.md` + un módulo principal por tarea + complementos por dependencia concreta + `checklist_tesis_mti.md` al cierre o revisión.

Core: base; problema/objetivos; metodología de investigación; redacción académica; checklist de cierre. Condicionales: revisión bibliográfica para fuentes/estado del arte; datos para fuentes o contexto Chile; metodología técnica para pipeline, datos, IA o sistema; diseño de software para implementación; citas para atribución/bibliografía; discusión para capítulos finales. Esta decisión es de routing y no transforma cada archivo en una skill compuesta.

Actualmente ningún archivo cumple de forma fiable el rol de router: el README está desalineado con la topología real y el `CONTRIBUTING.md` conserva la misma convención de carpeta, numeración y `pack-chatgpt/`. El cambio de nombre informado no altera responsabilidades, pero convierte esas referencias en obsoletas para este proyecto.

## Generalidad y acoplamiento

La evidencia indica arquitectura híbrida: el núcleo sirve a una tesis MTI general; pipeline, software y varias exigencias de evaluación atienden tesis con componente técnico/IA/datos; el módulo de datos se especializa en Chile solo cuando ese contexto aplica. No hay evidencia de acoplamiento a una tesis particular.

## Hallazgos priorizados

### P1

1. `ROUTING_AMBIGUO`: README y CONTRIBUTING describen otra topología y otra política de nombres. Esto impide seguir de forma fiable la carga progresiva definida para el paquete actual.
2. `COBERTURA_FALTANTE_CONDICIONAL`: faltan controles operativos de diseño y evaluación experimental IA/ML. La base y pipeline los mencionan parcialmente, pero no evitan de forma explícita leakage ni guían splits, baselines, métricas, desbalance, sobreajuste, análisis de error, significancia o ablations cuando correspondan.

### P2

1. `SOBRECARGA_BASE`: la base contiene procedimientos repetidos de código, citación, metodología y formato que pertenecen a módulos activables.
2. `ROUTING_AMBIGUO`: `CONTRIBUTING.md` debe alinearse con la decisión de routing si se pretende que contribuidores mantengan este paquete particular.

### P3

No se identificaron hallazgos P3 independientes.

### P0

No se identificaron P0.

## Decisión de continuidad

P0 = 0; P1 = 2; AMBIGUEDAD_SIGNIFICATIVA = NO. Por la regla de routing indicada, corresponde un plan de ejecución Luna. No se aplicó ese plan y no se modificó ningún archivo bajo `skills/`.

`VALIDACION_FUNCIONAL_CON_TAREAS_REALES: NO_EJECUTADA`.
