Ejecuta exclusivamente una POST-AUDITORÍA FUNCIONAL Y ARQUITECTÓNICA
del paquete de skills de tesis MTI después del refactor aprobado.

MODELO:
GPT-5.6 Terra

ESFUERZO:
Medium

PROYECTO:
C:/rutinas-local/gen-ai-skills-root/gen-ai-skills-mrti

DOMINIO_LOGICO:
tesis-mti

FECHA:
20260913

EVIDENCIA:

docs/auditoria_tesis-mti_20260913.md
docs/plan_refactor_tesis-mti_luna_20260913.md
docs/ejecucion_tesis-mti_20260913.md
docs/validacion_tesis-mti_20260913.md
docs/estado_tesis-mti_20260913.md

ARCHIVOS MODIFICADOS:

README.md
CONTRIBUTING.md
skills/metodologia_tecnica_pipeline_reglas.md

OBJETIVO:
determinar si los hallazgos P1 originales quedaron resueltos,
si se introdujeron regresiones y si el dominio puede cerrarse como STABLE.

No ejecutes nuevos cambios.
No modifiques archivos.
No rediseñes la arquitectura.
No abras nuevas líneas de mejora salvo que constituyan una regresión
o un hallazgo P0/P1 nuevo y verificable.

## 1. REVISAR P1 ORIGINAL — ROUTING

Hallazgo original:

ROUTING_AMBIGUO

Verifica si ahora:

- README describe correctamente el paquete plano skills/;
- README usa los nombres reales actuales;
- README documenta carga progresiva;
- README no exige skills/<dominio>/;
- README no exige numeración;
- README no exige pack-chatgpt/;
- CONTRIBUTING es consistente con README;
- no se reintroducen convenciones inexistentes;
- el usuario puede seleccionar base, módulo principal y complementos
  sin ambigüedad.

Resultado obligatorio:

P1_ROUTING:
RESUELTO | NO_RESUELTO

## 2. REVISAR P1 ORIGINAL — COBERTURA EXPERIMENTAL IA/ML

Hallazgo original:

COBERTURA_FALTANTE_CONDICIONAL

Verifica si:

skills/metodologia_tecnica_pipeline_reglas.md

ahora cubre de forma explícita y condicional:

- estrategia de partición;
- train/validation/test o equivalente justificado;
- prevención de leakage;
- baseline;
- métricas;
- criterio de selección;
- semillas;
- desbalance cuando aplique;
- sobreajuste;
- análisis de error;
- significancia cuando corresponda;
- ablations cuando aporten evidencia.

Verifica además que:

- no sean requisitos universales para toda tesis MTI;
- no fije porcentajes arbitrarios;
- no imponga métricas concretas sin contexto;
- no invente datasets, algoritmos, thresholds, benchmarks o resultados.

Resultado obligatorio:

P1_EXPERIMENTACION_IA_ML:
RESUELTO | NO_RESUELTO

## 3. REVISAR ARQUITECTURA

Confirma si continúa siendo válida:

ARQUITECTURA:
PLANA_MANTENER

Evalúa únicamente si los cambios realizados introdujeron evidencia nueva
que obligue a modificar esta decisión.

No propongas subdirectorios ni SKILL.md salvo evidencia nueva y fuerte.

## 4. REVISAR A004

A004 estaba BLOCKED:

compactación de instrucciones_base_tesis_mti.md

Verifica que:

- no fue ejecutada;
- continúa siendo P2;
- sigue requiriendo validación funcional con tareas reales;
- no bloquea el cierre del workflow.

Resultado:

A004:
BACKLOG_NO_BLOQUEANTE | BLOQUEANTE

## 5. REGRESIONES

Busca exclusivamente regresiones provocadas por A001–A003:

- contradicciones README/CONTRIBUTING;
- routing inconsistente;
- pérdida de reglas válidas;
- requisitos IA/ML convertidos indebidamente en universales;
- duplicación crítica;
- cambios de alcance no autorizados;
- contradicciones metodológicas nuevas.

Resultado:

REGRESIONES:
NO | SI

Si SI, clasifícalas P0/P1/P2/P3.

## 6. VALIDACIÓN FUNCIONAL REAL

Mantén explícitamente:

VALIDACION_FUNCIONAL_CON_TAREAS_REALES:
NO_EJECUTADA

La post-auditoría sigue siendo estática.

No confundas resolución documental/arquitectónica con eficacia práctica.

## 7. PRIORIZACIÓN FINAL

Reclasifica:

P0:
P1:
P2:
P3:

No mantengas P1 como histórico si ya fue resuelto.

Los hallazgos resueltos deben registrarse como RESUELTOS,
no como backlog activo.

## 8. DECISIÓN DE CIERRE

Puede cerrarse como STABLE si:

P0 = 0
P1 = 0
REGRESIONES = NO
AMBIGUEDAD_SIGNIFICATIVA = NO
VALIDACION_MECANICA = PASS

La existencia de A004 como P2 no bloquea el cierre.

Si se cumplen:

ESTADO_WORKFLOW:
STABLE

VALIDACION_FINAL:
PASS

Si no:

ESTADO_WORKFLOW:
REQUIERE_AJUSTES

## 9. ARTEFACTOS

Genera:

docs/post_auditoria_tesis-mti_20260913.md

Actualiza:

docs/estado_tesis-mti_20260913.md

No modifiques ningún archivo fuera de docs/.

## 10. RESPUESTA EN CHAT

Responde únicamente:

P1_ROUTING:
P1_EXPERIMENTACION_IA_ML:
ARQUITECTURA:
A004:
REGRESIONES:
P0:
P1:
P2:
P3:
AMBIGUEDAD_SIGNIFICATIVA:
VALIDACION_MECANICA:
VALIDACION_FUNCIONAL_CON_TAREAS_REALES:
VALIDACION_FINAL:
ESTADO_WORKFLOW:
