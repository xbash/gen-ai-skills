# Plan de ejecución Luna — tesis MTI

Fecha: 2026-09-13
Origen: `docs/auditoria_tesis-mti_20260913.md`
Estado: PROPUESTO; no ejecutado.

## Precondiciones actuales verificadas

- El paquete funcional es plano: `skills/` contiene once Markdown sin subdirectorios ni `SKILL.md`.
- Los nombres actuales no tienen prefijos numéricos.
- El README y CONTRIBUTING describen una topología por dominio, nombres `00_*`/`NN_*` y `pack-chatgpt/` que no corresponde al paquete actual.
- La base y el pipeline ya mencionan reproducibilidad, semillas, versiones, logs, métricas y artefactos.
- No hay reglas operativas específicas para splits, leakage, baselines, desbalance, sobreajuste, análisis de error, significancia o ablations en tesis IA/ML.

## Acciones

| ID | Estado | Archivos | Acción autorizable | Resultado futuro esperado | Dependencia |
|---|---|---|---|---|---|
| A001 | READY | `README.md` | Sustituir las instrucciones genéricas incompatibles por un router exacto del paquete plano: mapa de los once archivos actuales, política de carga progresiva y condición de uso del checklist. | Un usuario podrá seleccionar base, módulo principal y complementos sin aplicar una topología inexistente. | Ninguna. |
| A002 | READY | `CONTRIBUTING.md` | Alinear la guía de contribución con los nombres y topología reales de este paquete; eliminar solo referencias que obligan a carpetas, numeración o `pack-chatgpt/` inexistentes. | Las futuras contribuciones no reintroducirán una convención incompatible. | A001 para preservar una política única de routing. |
| A003 | READY | `skills/metodologia_tecnica_pipeline_reglas.md` | Incorporar una sección condicional, activada solo para experimentos IA/ML, que exija documentar split, prevención de leakage, baseline, métrica y criterio de selección; y considerar desbalance, sobreajuste, análisis de error, significancia y ablación cuando correspondan. | La cobertura experimental será explícita sin imponer requisitos IA/ML a tesis MTI no experimentales. | Ninguna. |
| A004 | BLOCKED | `skills/instrucciones_base_tesis_mti.md` y módulos especializados | Evaluar una compactación de reglas repetidas en la base, conservando invariantes transversales y delegando procedimientos. | Menor carga contextual, si una validación con tareas reales confirma que no se pierden instrucciones necesarias. | Evidencia de uso y validación funcional; no ejecutar solo por auditoría estática. |

## Orden y validación mínima por acción

1. A001: verificar nombres, mapa y routing contra el contenido existente de `skills/`.
2. A002: verificar que CONTRIBUTING no contradiga README ni reintroduzca la topología anterior.
3. A003: revisar que la nueva sección sea condicional y no invente métricas, resultados, datasets o requisitos universales.
4. Tras A001–A003: revisar referencias internas, Markdown, codificación y `git diff --check` si el checkout pasa a estar disponible como repositorio Git.
5. A004 permanece bloqueada hasta realizar tareas representativas de tesis y comparar la carga progresiva con el paquete actual.

## Límites

Este plan no autoriza subdirectorios, `SKILL.md`, fusiones, separaciones, creación de nuevas skills, ni modificaciones automáticas. No demuestra ahorro de tokens ni preservación de calidad: ambas afirmaciones requieren validación funcional con tareas reales.
