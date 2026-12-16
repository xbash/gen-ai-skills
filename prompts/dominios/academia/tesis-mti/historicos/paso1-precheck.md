Actúa exclusivamente como inspector mecánico del proyecto especializado de skills
para tesis MTI.

MODELO:
GPT-5.6 Luna

ESFUERZO:
Low

PROYECTO:
C:/rutinas-local/gen-ai-skills-root/gen-ai-skills-mrti

DOMINIO_LOGICO:
tesis-mti

RUTA_SKILLS:
skills/

FECHA:
20260913

OBJETIVO:
determinar mecánicamente el estado real del paquete de skills utilizado para
apoyar una tesis de grado MTI.

IMPORTANTE:
este proyecto no utiliza la forma skills/<dominio>/.
El directorio skills/ completo constituye el paquete funcional de tesis que
debe inspeccionarse.

No audites todavía la calidad de la arquitectura.
No propongas fusiones.
No propongas separaciones.
No reescribas contenido.
No modifiques archivos.
No evalúes todavía si la metodología de tesis es correcta.
No avances automáticamente a fases posteriores.

## 1. INSPECCIÓN

Inspecciona recursivamente:

skills/

Identifica:

- archivos Markdown;
- archivos vacíos;
- placeholders;
- instrucciones operativas reales;
- instrucciones base;
- módulos especializados;
- checklist;
- subdirectorios;
- directorios con SKILL.md;
- archivos aparentemente auxiliares.

No clasifiques un archivo como operativo únicamente por su nombre.

## 2. INVENTARIO ESPERADO

Verifica específicamente la existencia y contenido real de:

- 00_instrucciones_base_tesis_mti.md
- 01_problema_objetivos_alcance_reglas.md
- 02_revision_bibliografica_matriz_reglas.md
- 03_metodologia_investigacion_reglas.md
- 04_metodologia_tecnica_pipeline_reglas.md
- 05_datos_fuentes_chile_reglas.md
- 06_diseno_software_scripts_reglas.md
- 07_redaccion_academica_tesis_reglas.md
- 08_citas_referencias_antiplagio_reglas.md
- 09_discusion_conclusiones_limitaciones_reglas.md
- 10_checklist_tesis_mti.md

No asumas que todos son skills independientes.

En esta fase solo determina si contienen instrucciones operativas reales.

## 3. CLASIFICACIÓN

Clasifica el paquete exclusivamente como:

EMPTY
PLACEHOLDER_ONLY
FUNCTIONAL
MIXED
INVALID

Definiciones:

EMPTY:
no existe contenido operativo suficiente.

PLACEHOLDER_ONLY:
los archivos existen pero son esqueletos o contenido nominal.

FUNCTIONAL:
el paquete contiene instrucciones operativas reales y utilizables.

MIXED:
coexisten instrucciones funcionales y placeholders/no funcionales.

INVALID:
no puede realizarse una evaluación mecánica fiable.

## 4. OTROS ARCHIVOS DEL PROYECTO

Inspecciona únicamente como contexto estructural, sin auditarlos todavía:

- README.md
- CHANGELOG.md
- CONTRIBUTING.md
- prompts/
- workflows/
- templates/
- docs/
- checklists/
- agents/
- .agents/
- .codex/

Determina solamente si existen y si parecen contener infraestructura
complementaria al paquete.

No mezcles su contenido con la clasificación funcional de skills/.

## 5. SALIDA

Genera:

docs/precheck_tesis-mti_20260913.md
docs/estado_tesis-mti_20260913.md

El precheck debe contener:

- ruta inspeccionada;
- número de Markdown;
- archivos no vacíos;
- módulos operativos;
- auxiliares;
- placeholders;
- subdirectorios;
- SKILL.md;
- clasificación;
- fundamento mecánico;
- routing recomendado.

## 6. ROUTING

Si:

EMPTY
→ diseño desde cero

PLACEHOLDER_ONLY
→ diseño

FUNCTIONAL
→ auditoría funcional con GPT-5.6 Terra / Medium

MIXED
→ auditoría híbrida con GPT-5.6 Terra / Medium

INVALID
→ STOP

## 7. RESPUESTA EN CHAT

Responde únicamente:

DOMINIO_LOGICO:
ESTADO:
MARKDOWN_SKILLS:
MODULOS_OPERATIVOS:
AUXILIARES:
PLACEHOLDERS:
SUBDIRECTORIOS:
SKILL_MD:
INFRAESTRUCTURA_PROYECTO:
RUTA_SIGUIENTE:
MODELO:
ESFUERZO:
