Ejecuta exclusivamente una VALIDACIÓN MECÁNICA POST-EJECUCIÓN.

MODELO:
GPT-5.6 Luna

ESFUERZO:
Low

PROYECTO:
C:/rutinas-local/gen-ai-skills-root/gen-ai-skills-mrti

DOMINIO_LOGICO:
tesis-mti

FECHA:
20260913

EVIDENCIA:

docs/plan_refactor_tesis-mti_luna_20260913.md
docs/ejecucion_tesis-mti_20260913.md
docs/auditoria_tesis-mti_20260913.md
docs/estado_tesis-mti_20260913.md

ARCHIVOS MODIFICADOS AUTORIZADOS:

README.md
CONTRIBUTING.md
skills/metodologia_tecnica_pipeline_reglas.md

OBJETIVO:
verificar mecánicamente que las acciones A001–A003 fueron ejecutadas
según el plan y que A004 permanece sin ejecutar.

No audites arquitectura.
No propongas mejoras.
No modifiques archivos.
No ejecutes refactor.
No reabras decisiones ya tomadas.

## VALIDAR A001

README.md debe:

- describir skills/ como paquete funcional plano;
- usar los nombres reales actuales;
- no exigir prefijos numéricos;
- no exigir skills/<dominio>/;
- no exigir pack-chatgpt/;
- documentar carga progresiva;
- incluir base + módulo principal + complementos por dependencia;
- reservar checklist_tesis_mti.md para revisión/cierre.

Resultado:

A001_VALIDACION: PASS | FAIL

## VALIDAR A002

CONTRIBUTING.md debe:

- ser consistente con README;
- no imponer carpetas por dominio;
- no imponer numeración;
- no imponer pack-chatgpt/;
- no imponer SKILL.md;
- no imponer subdirectorios sin justificación;
- conservar reglas válidas de contribución.

Resultado:

A002_VALIDACION: PASS | FAIL

## VALIDAR A003

skills/metodologia_tecnica_pipeline_reglas.md debe contener
una sección condicional para experimentos IA/ML.

Debe cubrir, cuando correspondan:

- train/validation/test o equivalente justificado;
- prevención de leakage;
- baseline;
- métricas;
- criterio de selección;
- semillas;
- desbalance;
- sobreajuste;
- análisis de error;
- significancia;
- ablations.

Debe ser explícitamente condicional.

No debe imponer:

- porcentajes de split fijos;
- métricas universales;
- algoritmos concretos;
- datasets concretos;
- valores de semillas;
- thresholds;
- benchmarks;
- resultados.

Resultado:

A003_VALIDACION: PASS | FAIL

## VALIDAR A004

Verificar:

- skills/instrucciones_base_tesis_mti.md no fue modificado por A004;
- A004 sigue BLOCKED;
- no se ejecutó compactación de base.

Resultado:

A004_VALIDACION: PASS | FAIL

## CONTROL DE ALCANCE

Verificar que no existan cambios funcionales no autorizados en:

skills/

fuera de:

skills/metodologia_tecnica_pipeline_reglas.md

No considerar como violación los artefactos de docs/ generados por el workflow.

Resultado:

CAMBIOS_FUERA_DE_ALCANCE: SI | NO

## VALIDACIONES DE ARCHIVO

Para los tres archivos modificados verifica:

- Markdown estructural;
- UTF-8;
- BOM;
- LF;
- trailing whitespace;
- referencias internas obsoletas.

Si Git está disponible:

git diff --check

Si no está disponible:

GIT_DIFF_CHECK: NO_EJECUTADO

No lo consideres FAIL por sí solo.

## DECISIÓN

VALIDACION_FINAL:

PASS
si:
- A001_VALIDACION=PASS
- A002_VALIDACION=PASS
- A003_VALIDACION=PASS
- A004_VALIDACION=PASS
- CAMBIOS_FUERA_DE_ALCANCE=NO

En cualquier otro caso:

VALIDACION_FINAL: FAIL

## ARTEFACTO

Genera:

docs/validacion_tesis-mti_20260913.md

## RESPUESTA EN CHAT

Responde únicamente:

A001_VALIDACION:
A002_VALIDACION:
A003_VALIDACION:
A004_VALIDACION:
CAMBIOS_FUERA_DE_ALCANCE:
MARKDOWN:
UTF8:
BOM:
EOL:
TRAILING_WHITESPACE:
REFERENCIAS_OBSOLETAS:
GIT_DIFF_CHECK:
VALIDACION_FINAL:
