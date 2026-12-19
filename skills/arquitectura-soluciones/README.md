# Dominio: Arquitectura de soluciones

Dominio para concebir, evaluar, decidir y documentar soluciones tecnológicas que responden a un problema de negocio: alcance, interesados, atributos de calidad, alternativas, integración entre sistemas, transición y gobierno de decisiones.

El diseño interno de un componente de software (capas, patrones, módulos, algoritmos y estructuras de datos) no pertenece a este dominio: se carga desde `skills/ingenieria-software/diseno_arquitectura_reglas.md`.

## Archivos

| Archivo | Uso recomendado |
| --- | --- |
| `instrucciones_base_arquitectura.md` | Instrucción base para cualquier tarea de arquitectura de soluciones. |
| `vision_requisitos_negocio_reglas.md` | Problema, interesados, drivers de negocio, atributos de calidad, restricciones, supuestos y alcance. |
| `alternativas_decision_reglas.md` | Construir, comprar o reutilizar; evaluación de proveedores, TCO, matriz de decisión y ADR. |
| `integracion_datos_reglas.md` | Paisaje de sistemas, patrones de integración, contratos, datos maestros, consistencia y flujos. |
| `vistas_documentacion_reglas.md` | Vistas C4 / 4+1, documento de arquitectura de solución, diagramas, transición actual→objetivo y marcos de referencia. |
| `checklist_revision_arquitectura.md` | Checklist de revisión o cierre de una propuesta de arquitectura. |

## Uso recomendado

1. Cargar `instrucciones_base_arquitectura.md` como instrucción principal.
2. Agregar un módulo principal según la tarea.
3. Incluir `checklist_revision_arquitectura.md` solo al revisar o cerrar una propuesta.

## Carga selectiva y combinaciones

Patrón normal: `README` + `instrucciones_base_arquitectura.md` + un módulo principal.

| Tarea | Módulo principal | Complementos condicionales |
| --- | --- | --- |
| Entender una iniciativa o definir el alcance de una solución | `vision_requisitos_negocio_reglas.md` | — |
| Elegir entre opciones, productos o proveedores | `alternativas_decision_reglas.md` | `vision_requisitos_negocio_reglas.md` si los criterios no están definidos |
| Conectar sistemas, mover o sincronizar datos | `integracion_datos_reglas.md` | `alternativas_decision_reglas.md` si hay que elegir patrón o plataforma |
| Redactar el documento de arquitectura o diagramas | `vistas_documentacion_reglas.md` | El módulo que aporte el contenido de cada sección |
| Revisar una propuesta existente | `checklist_revision_arquitectura.md` | Los módulos de las secciones con hallazgos |

Enlaces con otros dominios, solo por dependencia concreta:

- Diseño interno de un componente: `skills/ingenieria-software/diseno_arquitectura_reglas.md`.
- Ciclo de vida, matriz `REQ | DIS | PRU` y puerta de control de diseño: `skills/ingenieria-software/ciclo-vida/03_diseno.md`.
- Plataforma cloud, IaC y Kubernetes: `skills/operaciones-tecnologia/cloud_iac_kubernetes_reglas.md`.
- Continuidad, RPO/RTO y DR: `skills/operaciones-tecnologia/incidentes_cambios_dr_reglas.md`.
- Plataformas de datos distribuidas: `skills/ciencia-ingenieria-datos/big_data_sistemas_distribuidos_reglas.md`.
- Soluciones con LLM, RAG o agentes: `skills/desarrollo-ia/sistemas_generativos/llm_rag_agentes_reglas.md`.
- Modelado de amenazas y gobierno de seguridad: `skills/seguridad-appsec/gobernanza_secure_sdlc_modelado_reglas.md`.

## Principios del dominio

- Partir del problema y de los atributos de calidad, no de la tecnología.
- Proponer la solución más simple que cumpla los requisitos y permita evolución razonable.
- Toda decisión relevante declara alternativas, criterios, trade-offs y consecuencias.
- Distinguir hechos verificados, supuestos, estimaciones y recomendaciones; no inventar costos, capacidades ni compatibilidades.
- Diseñar la transición desde el estado actual, no solo el estado objetivo.
- La IA recomienda; la decisión corresponde al responsable humano.
