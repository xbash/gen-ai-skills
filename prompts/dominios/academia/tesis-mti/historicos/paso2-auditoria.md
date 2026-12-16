Aplica estrictamente una auditoría funcional y arquitectónica del paquete de skills
del proyecto de tesis MTI.

MODELO:
GPT-5.6 Terra

ESFUERZO:
Medium

PROYECTO:
C:/rutinas-local/gen-ai-skills-root/gen-ai-skills-mrti

DOMINIO_LOGICO:
tesis-mti

RUTA_SKILLS:
skills/

FECHA:
20260913

ESTADO_PRECHECK:
FUNCTIONAL

EVIDENCIA PREVIA:

docs/precheck_tesis-mti_20260913.md
docs/estado_tesis-mti_20260913.md

OBJETIVO:
auditar funcional y arquitectónicamente el paquete completo de skills destinado
a apoyar una tesis MTI.

IMPORTANTE:
el directorio skills/ completo constituye el paquete funcional.
No se aplica aquí la convención skills/<dominio>/.

No repitas el PRECHECK.
No modifiques archivos.
No ejecutes refactor.
No crees nuevas skills todavía.
No avances automáticamente a fases posteriores.

## 1. ALCANCE DE LA AUDITORÍA

Lee el contenido completo de:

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

Lee también, solo como contexto estructural y de routing:

- README.md
- CONTRIBUTING.md
- CHANGELOG.md

No uses auditorías históricas como evidencia normativa salvo para detectar
inconsistencias explícitas.

## 2. PREGUNTA CENTRAL

Determina si la arquitectura actual de 00–10 constituye un sistema:

- suficiente;
- coherente;
- modular;
- no redundante;
- reusable;
- reproducible;
- metodológicamente riguroso;
- eficiente en carga contextual;
- adecuado para apoyar una tesis MTI sin mezclar responsabilidades.

No asumas que 11 archivos son demasiados o muy pocos.
Evalúa por responsabilidad operativa, no por conteo.

## 3. COBERTURA FUNCIONAL

Evalúa si el paquete cubre adecuadamente:

- formulación del problema;
- pregunta de investigación;
- hipótesis cuando corresponda;
- objetivo general;
- objetivos específicos;
- alcance;
- revisión bibliográfica;
- matriz de literatura;
- marco teórico;
- metodología de investigación;
- metodología técnica;
- diseño experimental;
- datasets;
- fuentes de datos;
- contexto Chile cuando aplique;
- particiones train/validation/test;
- prevención de leakage;
- selección de baseline;
- métricas;
- semillas;
- control de versiones;
- registro experimental;
- trazabilidad;
- reproducibilidad;
- diseño de software;
- scripts/notebooks;
- redacción académica;
- citas/referencias;
- integridad académica;
- discusión;
- conclusiones;
- limitaciones;
- trabajo futuro;
- checklist de cierre.

No declares faltante una capacidad si ya está cubierta de forma suficiente por otro módulo.

## 4. FRONTERAS ENTRE MÓDULOS

Presta especial atención a:

### 03 vs 04

`03_metodologia_investigacion_reglas.md`
vs
`04_metodologia_tecnica_pipeline_reglas.md`

Determina si:

- tienen responsabilidades diferentes;
- existe duplicación metodológica;
- investigación y pipeline están correctamente desacoplados;
- alguno contiene reglas que deberían vivir en el otro.

### 04 vs 05

Metodología técnica/pipeline
vs
datos/fuentes Chile.

Revisa:

- selección de fuentes;
- adquisición;
- preprocessing;
- integración;
- control de calidad;
- versionado;
- trazabilidad;
- leakage.

### 04 vs 06

Pipeline técnico
vs
diseño de software/scripts.

Determina si 06:

- aporta responsabilidad propia;
- debe cargarse solo cuando haya implementación;
- duplica reproducibilidad o pipeline.

### 07 vs 08

Redacción académica
vs
citas/referencias/antiplagio.

Evalúa si existe duplicación en:

- estilo;
- paráfrasis;
- evidencia;
- atribución;
- referencias;
- integridad académica.

### 07 vs 09

Redacción general
vs
discusión/conclusiones/limitaciones.

Determina si 09 tiene workflow propio suficiente para justificar su independencia.

### 00 vs resto

Evalúa especialmente si:

`00_instrucciones_base_tesis_mti.md`

está sobrecargado.

Debe contener solo invariantes y reglas transversales que realmente necesiten
estar siempre cargadas.

Identifica reglas que podrían delegarse a módulos especializados.

## 5. CARGA PROGRESIVA

Evalúa si el paquete debería utilizar una política explícita del tipo:

README
+ 00 base
+ 1 módulo principal
+ complementos solo por dependencia concreta
+ checklist 10 al cierre/revisión

Determina:

- qué archivo funciona como router;
- qué módulos deben ser CORE;
- cuáles deben activarse condicionalmente;
- si algún módulo se carga innecesariamente en casi todas las tareas.

No propongas compound skills salvo beneficio concreto.

## 6. SIMPLE VS COMPOUND

Evalúa si la arquitectura plana actual debe mantenerse.

Solo recomendar subdirectorios + SKILL.md si existe beneficio verificable en:

- encapsulación;
- recursos propios;
- templates propios;
- checklists específicos;
- scripts;
- ejemplos;
- routing independiente;
- crecimiento previsible.

No migrar a SKILL.md por uniformidad.

## 7. REPRODUCIBILIDAD

Audita explícitamente si las reglas cubren:

- semillas;
- splits;
- prevención de leakage;
- versiones de datasets;
- versiones de código;
- versiones de librerías;
- hardware/software;
- parámetros;
- configuración;
- artefactos;
- logs;
- métricas;
- modelos;
- trazabilidad de resultados.

Distingue:

- requisito transversal;
- requisito específico de experimento;
- requisito específico de implementación.

Evita duplicarlo en múltiples módulos si puede resolverse mediante routing claro.

## 8. RIGOR METODOLÓGICO

Evalúa presencia y coherencia de reglas sobre:

- pregunta de investigación;
- hipótesis;
- variables;
- validez interna;
- validez externa;
- sesgo de selección;
- sobreajuste;
- desbalance;
- leakage;
- métricas inadecuadas;
- significancia estadística cuando corresponda;
- análisis de error;
- baselines;
- ablation studies cuando corresponda;
- limitaciones.

No conviertas toda técnica posible en requisito obligatorio.

## 9. RIESGOS Y ÉTICA

Revisa si el paquete contempla adecuadamente:

- privacidad;
- datos personales;
- sesgos;
- fairness cuando aplique;
- seguridad;
- uso de fuentes confiables;
- límites de evidencia;
- no inventar papers, métricas, datasets o resultados;
- restricciones regulatorias cuando correspondan;
- contexto chileno cuando sea relevante.

No agregues normativa externa durante esta auditoría salvo para señalar una brecha estructural.

## 10. GENERALIDAD VS ACOPLAMIENTO A UNA TESIS PARTICULAR

Evalúa qué partes son:

- reutilizables para cualquier tesis MTI;
- específicas de tesis de IA/datos;
- específicas del contexto Chile;
- potencialmente demasiado acopladas a un caso concreto.

No elimines especificidad útil automáticamente.

Determina si el proyecto busca:

A. skill reusable para cualquier tesis MTI;
B. skill específica para una tesis concreta;
C. arquitectura híbrida.

Infierelo solo a partir del contenido y documentación existente.

## 11. REDUNDANCIA Y GRANULARIDAD

Para cada módulo determina:

- responsabilidad principal;
- trigger;
- dependencias;
- contenido único;
- contenido repetido;
- necesidad de existencia independiente.

Clasifica posibles problemas como:

- SOBRECARGA_BASE
- DUPLICACION
- SOLAPAMIENTO_JUSTIFICADO
- SOBRESEGMENTACION
- SUBSEGMENTACION
- ROUTING_AMBIGUO
- COBERTURA_FALTANTE

No confundas solapamiento temático con duplicación perjudicial.

## 12. PRIORIZACIÓN

Clasifica hallazgos:

P0 = crítico
P1 = relevante/bloqueante
P2 = mejora no bloqueante
P3 = mantenimiento menor

## 13. DECISIONES OBLIGATORIAS

Determina explícitamente:

ESTADO_AUDITORIA:
COBERTURA:
SOBRECARGA_BASE:
REDUNDANCIA:
SOBREFRAGMENTACION:
SUBFRAGMENTACION:
ROUTING:
CARGA_PROGRESIVA:
REPRODUCIBILIDAD:
RIGOR_METODOLOGICO:
RIESGOS_ETICOS_PRIVACIDAD:
SKILLS_FALTANTES:
FUSIONES_REQUERIDAS:
SEPARACIONES_REQUERIDAS:
MODULOS_CONDICIONALES:
ARQUITECTURA:
SUBDIRECTORIOS:
SKILL_MD:
P0:
P1:
P2:
P3:
AMBIGUEDAD_SIGNIFICATIVA:
RIESGO_METODOLOGICO:
PLAN_EJECUCION_LUNA:
GATE_TERRA_HIGH:

## 14. ROUTING

Si:

P0 = 0
P1 = 0
AMBIGUEDAD_SIGNIFICATIVA = NO

entonces:

PLAN_EJECUCION_LUNA: NO_REQUERIDO
RUTA_SIGUIENTE: CIERRE

P2/P3 pueden quedar como backlog no bloqueante.

Si existen P0/P1:

PLAN_EJECUCION_LUNA: REQUERIDO

y genera:

docs/plan_refactor_tesis-mti_luna_20260913.md

El plan debe usar acciones READY/BLOCKED y separar:

- precondiciones actuales;
- resultados futuros.

## 15. ARTEFACTOS

Genera o actualiza:

docs/auditoria_tesis-mti_20260913.md
docs/estado_tesis-mti_20260913.md

Si corresponde:

docs/plan_refactor_tesis-mti_luna_20260913.md

No modifiques todavía ningún archivo bajo skills/.

## 16. RESPUESTA EN CHAT

Responde únicamente:

ESTADO_AUDITORIA:
COBERTURA:
SOBRECARGA_BASE:
REDUNDANCIA:
SOBREFRAGMENTACION:
SUBFRAGMENTACION:
ROUTING:
CARGA_PROGRESIVA:
REPRODUCIBILIDAD:
RIGOR_METODOLOGICO:
RIESGOS_ETICOS_PRIVACIDAD:
SKILLS_FALTANTES:
FUSIONES_REQUERIDAS:
SEPARACIONES_REQUERIDAS:
MODULOS_CONDICIONALES:
ARQUITECTURA:
SUBDIRECTORIOS:
SKILL_MD:
P0:
P1:
P2:
P3:
AMBIGUEDAD_SIGNIFICATIVA:
RIESGO_METODOLOGICO:
PLAN_EJECUCION_LUNA:
GATE_TERRA_HIGH:
RUTA_SIGUIENTE:
