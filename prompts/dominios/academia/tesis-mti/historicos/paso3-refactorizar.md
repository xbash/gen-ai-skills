Aplica estrictamente una ejecución determinista del plan aprobado.

MODELO:
GPT-5.6 Luna

ESFUERZO:
Medium

PROYECTO:
C:/rutinas-local/gen-ai-skills-root/gen-ai-skills-mrti

DOMINIO_LOGICO:
tesis-mti

FECHA:
20260913

PLAN:
docs/plan_refactor_tesis-mti_luna_20260913.md

EVIDENCIA:
docs/auditoria_tesis-mti_20260913.md
docs/estado_tesis-mti_20260913.md

OBJETIVO:
ejecutar exclusivamente las acciones READY del plan.

ACCIONES AUTORIZADAS:

A001
A002
A003

ACCION NO AUTORIZADA:

A004

No ejecutes A004 bajo ninguna circunstancia.

No reaudites.
No rediseñes.
No propongas nuevas skills.
No crees subdirectorios.
No crees SKILL.md.
No fusiones módulos.
No separes módulos.
No amplíes alcance.
No modifiques archivos fuera de los explicitados por A001–A003.

## A001

Archivo:

README.md

Objetivo:
reemplazar instrucciones genéricas incompatibles por un router exacto del paquete plano actual.

Debe reflejar:

- skills/ como paquete funcional completo;
- nombres reales actuales de archivos;
- ausencia de prefijos numéricos;
- arquitectura plana;
- política de carga progresiva.

Routing esperado:

README/router
+ instrucciones_base_tesis_mti.md
+ un módulo principal por tarea
+ módulos secundarios solo por dependencia concreta
+ checklist_tesis_mti.md únicamente en revisión/cierre

Incluye un mapa claro de los módulos actuales.

No documentes rutas inexistentes.

Elimina referencias obligatorias a:

- skills/<dominio>/
- 00_*
- NN_*
- pack-chatgpt/

solo cuando correspondan a la topología antigua e incompatible.

No inventes infraestructura.

## A002

Archivo:

CONTRIBUTING.md

Dependencia:

A001 debe haber terminado con PASS.

Objetivo:
alinear la guía de contribución con la arquitectura real documentada en README.

Debe impedir que futuras contribuciones reintroduzcan:

- carpetas por dominio inexistentes;
- prefijos numéricos obligatorios;
- pack-chatgpt/ inexistente;
- SKILL.md obligatorio;
- subdirectorios sin justificación.

Debe preservar reglas válidas de contribución existentes que no contradigan la arquitectura actual.

README y CONTRIBUTING deben quedar consistentes.

## A003

Archivo:

skills/metodologia_tecnica_pipeline_reglas.md

Objetivo:
incorporar una sección condicional para experimentos IA/ML.

La sección debe activarse únicamente cuando la tesis incluya:

- aprendizaje supervisado;
- clasificación;
- regresión/predicción;
- estimación;
- comparación experimental de modelos;
- u otra evaluación empírica equivalente.

Debe exigir documentar, cuando corresponda:

1. estrategia de partición:
   - train;
   - validation;
   - test;
   - o equivalente justificado;

2. prevención de data leakage;

3. baseline explícito;

4. métricas y criterio de selección;

5. semillas;

6. tratamiento de desbalance cuando aplique;

7. control de sobreajuste;

8. análisis de error;

9. significancia estadística cuando metodológicamente corresponda;

10. ablation studies solo cuando aporten evidencia útil y sean pertinentes.

IMPORTANTE:

No conviertas estas reglas en requisitos universales para toda tesis MTI.

No inventes:

- porcentajes de splits;
- métricas concretas;
- datasets;
- algoritmos;
- valores de semillas;
- thresholds;
- benchmarks;
- resultados.

La selección específica debe depender del diseño experimental y evidencia disponible.

## A004

Debe permanecer:

BLOCKED

Motivo:

la compactación de instrucciones_base_tesis_mti.md requiere evidencia de uso y validación funcional con tareas representativas.

No modifiques:

skills/instrucciones_base_tesis_mti.md

por causa de A004.

## VALIDACIÓN POR ACCIÓN

Para cada acción registra:

ACTION_ID:
ARCHIVO:
ESTADO:
CAMBIOS_REALIZADOS:
CRITERIOS_CUMPLIDOS:
PROBLEMAS:

Estados válidos:

PASS
FAIL
SKIPPED

Si A001 falla:

- no ejecutes A002.

Si A003 falla:

- no improvises otra arquitectura;
- registra FAIL.

## VALIDACIÓN FINAL

Después de A001–A003:

1. verifica que README use solo rutas/nombres actuales;
2. verifica que CONTRIBUTING sea consistente con README;
3. verifica que A003 sea condicional;
4. verifica que A004 siga BLOCKED;
5. verifica que no haya cambios fuera de alcance;
6. verifica Markdown;
7. verifica UTF-8;
8. verifica LF;
9. verifica ausencia de trailing whitespace;
10. ejecuta si Git está disponible:

git diff --check

11. revisa:

git diff -- README.md CONTRIBUTING.md skills/metodologia_tecnica_pipeline_reglas.md

## ARTEFACTO

Genera:

docs/ejecucion_tesis-mti_20260913.md

## RESPUESTA EN CHAT

Responde únicamente:

A001:
A002:
A003:
A004:
ARCHIVOS_MODIFICADOS:
CAMBIOS_FUERA_DE_ALCANCE:
GIT_DIFF_CHECK:
INFORME:
ESTADO_EJECUCION:
