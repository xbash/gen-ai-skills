# DECISIONS — Decisiones vigentes

Fecha de corte: 2026-12-28 (America/Santiago)

## Integración de skills globales (IS-GLOBAL-20261011)

- `skills/ingenieria-software/` es la fuente técnica rectora. Las skills globales actúan como adaptadores y no duplican esas reglas.
- `ingenieria-software` y `auditoria-software` son los únicos nombres canónicos para las funciones de ingeniería general y auditoría estructurada, respectivamente. Sus paquetes de distribución son `skills/skill-globales/ingenieria-software/` y `skills/skill-globales/auditoria-software/` (antes en `examples/`).
- `planificar-cambios` conserva la responsabilidad de producir planes; `ingenieria-software` aporta criterios técnicos y respeta los contratos locales. La auditoría es de solo lectura por defecto y no autoriza correcciones.
- Se retiraron las instalaciones y paquetes heredados `usar-reglas-dev` y `revisar-codigo-dev` en las cuatro rutas autorizadas por IS-06B. Los alias bajo `examples/gen-ia-codex/` ya estaban ausentes antes de esa operación.
- Esa consolidación no modificó las reglas rectoras, los AGENTS globales o locales, ni `planificar-cambios`. Las modificaciones posteriores constan en la sección siguiente.

## Skills globales (aprobadas por el usuario, 2026-10-22 y 2026-10-23)

| ID | Estado | Fecha | Decisión | Motivo |
|---|---|---|---|---|
| SG-01 | aprobada | 2026-10-22 | `skills/skill-globales/` es la fuente única de las skills globales; las copias en el perfil de usuario y en cada proyecto son derivadas y se generan con `sincronizar_skills_en_proyecto.ps1`. | Retomar un trabajo con cualquier agente sin depender de lo instalado en `~/.claude/skills` o `~/.codex/skills`. |
| SG-02 | reemplazada por SG-13 | 2026-10-22 | Las copias `.agents/`, `.claude/` y `.gemini/` de este repositorio se versionan y se publican tal como están; no se ignoran. | Es el proyecto madre del uso de IA del usuario. |
| SG-03 | aprobada | 2026-10-22 | La versión de referencia de las skills es la de `~/.claude/skills`, validada por el usuario durante meses; el usuario la copia al repositorio. | Skills probadas y bien definidas. |
| SG-04 | aprobada | 2026-10-23 | LF siempre, en todas las skills y en `AGENTS.md`; se agregan `.editorconfig` y `.gitattributes`. | Evitar saltos de línea mezclados (CRLF/LF). |
| SG-05 | aprobada | 2026-10-23 | El contenido de las skills es agnóstico a la tecnología: no nombra proveedores ni herramientas. El mapeo de rutas por herramienta vive solo en el README de `skill-globales/` y en el script. | El proyecto debe poder usarse con cualquier agente. |
| SG-06 | aprobada | 2026-10-23 | Los archivos Markdown rectores llevan nombre en inglés. `PLAN.md` es siempre el plan canónico y manda sobre otros planes, que se renombran o consolidan con confirmación. `auditar-contratos-proyecto` lo evalúa. | Coherencia con `CONTEXT`, `DECISIONS` y `HANDOFF`. |
| SG-07 | aprobada | 2026-10-23 | No se modifica por ahora la dependencia de `ingenieria-software` y `auditoria-software` respecto del dominio `skills/ingenieria-software/`. | El proyecto que lo motivaba aún no se modificará. |
| SG-08 | aprobada | 2026-10-23 | `alinear-rectores-proyecto` es una skill separada de `consolidar-sesion-proyecto`: la primera detecta y alinea los demás rectores (modo detectar o aplicar con autorización); la segunda escribe solo `CONTEXT`, `DECISIONS` y `HANDOFF`. El orden de cierre consta en la sección «Flujo de cierre» de `AGENTS.md`: sincronizar, alinear rectores, commit, consolidar, commit aparte, precheck y push. | Cada skill responde a un caso distinto; mezclarlas perjudicaría el resto del flujo. |
| SG-09 | aprobada | 2026-10-23 | `~/.codex/skills/` no se elimina hasta nuevo aviso. | Evitar pérdidas; sus copias antiguas conviven con `~/.agents/skills/`. |
| SG-10 | aprobada | 2026-10-23 | `docs/archivados/` no se versiona: se agrega a `.gitignore` y se quita del índice de Git; queda solo en el equipo local. Se eliminaron `docs/archivados/eliminar/` y `docs/archivados/sesiones/`, y las rutas de usuario se sustituyen por `<ruta-usuario>`. | El material histórico contenía rutas personales y un correo personal que no deben sincronizarse. El historial ya publicado conserva esos datos; no se reescribe. |

## Estructura de proyectos y dominio academia (2026-10-31 y 2026-11-03)

| ID | Estado | Fecha | Decisión | Motivo |
|---|---|---|---|---|
| SG-11 | aprobada | 2026-11-03 | Los proyectos de tipo app, web y data llevan como mínimo los directorios `app`, `data`, `docs`, `src`, `tests`, `logs`, `prompts`, `input`, `output` e `images` (en plural `prompts` e `images`), documentados en `skills/ingenieria-software/estructura_proyecto_reglas.md`. Los proyectos existentes con otros nombres no se renombran por esta regla. | Estructura inicial común y reutilizable por las plantillas. |
| SG-12 | aprobada | 2026-10-31 | Se integró la skill de tesis MTI en `skills/academia/` y las instrucciones de notebooks pasaron a `academia/notebooks/`; se creó `evaluacion-cruzada-tesis`. `VERSION` no se modifica hasta decidir una publicación y los cambios quedan en `[Unreleased]`. Fuente: autorización expresa registrada en `docs/migraciones/academia/PLAN.md`. | Reorganizar academia por tareas sin compactar módulos ni perder la procedencia histórica. |

## Copias, incorporación de skills y actualización (2026-12-15)

| ID | Estado | Fecha | Decisión | Motivo |
|---|---|---|---|---|
| SG-13 | aprobada | 2026-12-15 | Este repositorio no versiona copias de las skills globales: se eliminaron `.agents/`, `.claude/` y `.gemini/` (commit `ca98fdc`). El script de sincronización copia `skills/skill-globales/` al perfil de usuario (`~/.agents`, `~/.claude`, `~/.gemini`) o a otros proyectos. Reemplaza a SG-02. | El usuario instala las skills desde la fuente en su perfil; las copias en el repositorio eran redundantes. Aprobación expresa del usuario en la sesión. |
| SG-14 | reemplazada por SG-22 | 2026-12-15 | `grill-me` se versiona como archivos propios en `skills/skill-globales/grill-me/`: se eliminó su `.git` anidado (clon de `github.com/enyonee/grill-me`, commit `b241b50`; copia en el respaldo local `respaldo/skills-actualizacion_20261215/`). Deja de actualizarse con `git pull` desde el original. | Un repositorio embebido no se puede versionar como archivos. Aprobación expresa del usuario. |
| SG-15 | reemplazada parcialmente por SG-22 | 2026-12-15 | Son skills globales, además de las anteriores: `descubrir-definir-proyecto`, `extraer-base-proyecto`, `find-skills`, `grill-me`, `playwright`, `ponytail` y `reverse-engineer-anything` (15 en total, listadas en `skills/skill-globales/README.md`). | Aprobado al autorizar `PLAN_actualizacion_skills` y la acción ALR-03 de la alineación de rectores. |
| SG-16 | aprobada | 2026-12-15 | Se ejecutó `docs/plans/PLAN_actualizacion_skills.md` (P01–P13) con sus decisiones D1–D10. D8 se corrigió durante la ejecución: tres archivos estaban en CRLF y se convirtieron a LF. | Corregir los hallazgos de la auditoría de skills. Autorización expresa del usuario. |
| SG-17 | aprobada | 2026-12-15 | Se ejecutó `docs/plans/PLAN_mejoras_auditoria_skills.md` (sección 4 de la auditoría del 2026-12-15) con sus decisiones D1–D8, commit `672500f`. Cada skill conserva su idioma; lo específico de Chile e incendios pasa a `references/` de cada skill geoespacial. P06 (eliminar los `agents/openai.yaml`) quedó fuera y se ejecutó después (SG-19). | Corregir los hallazgos de la auditoría nueva. Autorización expresa del usuario («autorizo ejecutar PLAN_mejoras_auditoria_skills»). |
| SG-18 | aprobada; en `prompts/` reemplazada por SG-21 | 2026-12-16 | Se eliminan del repositorio `CONTRIBUTING.md`, `SECURITY.md` y `examples/`, y se retiran sus referencias de `README.md` y `AGENTS.md`. Se versionan `VERSION`, `docs/auditoria/`, `docs/migraciones/`, `prompts/auditoria/` y `prompts/dominios/`, salvo `prompts/dominios/academia/tesis-mti/historicos/auditoria_skill_mrti_resultado.md`, que contiene rutas locales y queda sin seguimiento. Se commitean los cambios previos de `alinear-rectores-proyecto`, `auditar-contratos-proyecto`, `ingenieria-software` y el script de sincronización. Commit `121fabc`. | El usuario eliminó esos archivos y pidió commitear y publicar todos los cambios; eligió excluir el archivo con rutas locales y quitar las referencias rotas. |
| SG-19 | aprobada | 2026-12-16 | Se eliminan los 9 `agents/openai.yaml` de `skills/skill-globales/` y sus carpetas `agents/` (P06 del plan de mejoras), con respaldo verificado en `respaldo/skills-auditoria_20261215/`. | Son adaptadores de un proveedor concreto en skills que deben ser agnósticas (AGENTS.md). Pedido expreso del usuario («elimina los openai.yaml»). |

## Dominio, prompts, skills globales y roles (2026-12-18 y 2026-12-19)

| ID | Estado | Fecha | Decisión | Motivo |
|---|---|---|---|---|
| SG-20 | aprobada | 2026-12-18 | Se crea el dominio `skills/arquitectura-soluciones/`: README (router), `instrucciones_base_arquitectura.md`, cuatro módulos (`vision_requisitos_negocio_reglas.md`, `alternativas_decision_reglas.md`, `integracion_datos_reglas.md`, `vistas_documentacion_reglas.md`) y `checklist_revision_arquitectura.md`. El diseño interno de software sigue en `skills/ingenieria-software/diseno_arquitectura_reglas.md`; el dominio nuevo remite a él sin duplicarlo. | No existía un dominio de arquitectura de soluciones. El usuario pidió crearlo y eligió los cuatro módulos. |
| SG-21 | aprobada | 2026-12-19 | La estructura de `prompts/` es definitiva: `ajusta-skills/` (workflow por fase y `GUIA_EJECUCION_PROMPTS.md`), `audita-dominios/<dominio>/`, `audita-skills/` y `audita-skills2/`. Se eliminan `prompts/dominios/`, `prompts/mis-prompts/` y `prompts/archivados/README.md`. Reemplaza a SG-18 en lo relativo a `prompts/`. | Reorganización hecha por el usuario; confirmó que es definitiva («la estructura de prompts es definitiva»). |
| SG-22 | aprobada | 2026-12-19 | Se retiran de `skills/skill-globales/` `grill-me`, `ponytail`, `find-skills`, `playwright` y `reverse-engineer-anything`; quedan 10 skills globales. Reemplaza a SG-14 y, en esas cinco skills, a SG-15. | El usuario las eliminó y autorizó quitarlas del README de `skill-globales` (ALR-06). |
| SG-23 | aprobada | 2026-12-19 | `setup-skills/` (paquetes y repositorios de terceros descargados) se ignora en `.gitignore`. | Evitar versionar miles de archivos ajenos. Pedido expreso del usuario. |
| SG-24 | aprobada | 2026-12-19 | El trabajo se organiza en cuatro roles independientes del proveedor, definidos en `AGENTS.md` («Roles de trabajo y selección de modelos»): Analizador/Diseñador, Planificador, Ejecutor y Revisor/Verificador. El modelo de cada rol se asigna en la configuración de usuario de cada herramienta, no en el repositorio. En Claude: la sesión principal es el Analizador (Opus) y los otros tres son subagentes en `~/.claude/agents/` (`planificador` con Sonnet, `ejecutor` con Haiku y `revisor` con Opus), con la asignación en `~/.claude/CLAUDE.md`. El workflow v1.1 y su guía usan los nuevos roles. | No perder capacidad, calidad ni costo según el tipo de tarea. El usuario propuso los cuatro roles y eligió la opción de tres subagentes. |
| SG-25 | aprobada | 2026-12-19 | `.claude/settings.json` (configuración local de Claude Code en el repositorio) se ignora en `.gitignore`, igual que `settings.local.json`. Commit `04294d7`. | No publicar configuración local del agente. Pedido expreso del usuario. |
| SG-26 | aprobada | 2026-12-19 | Los cuatro roles (SG-24) se homologan en Codex CLI y Antigravity, con modelos verificados en la documentación oficial del 2026-12-19. Codex: Analizador = sesión principal con `gpt-6.3-astra` (`high`, modelo por defecto en `~/.codex/config.toml`); subagentes en `~/.codex/agents/`: `planificador` (`gpt-6.2-sol`, `medium`), `ejecutor` (`gpt-6-luna`, `low`) y `revisor` (`gpt-6.3-astra`, `high`); reglas en `~/.codex/AGENTS.md`. Antigravity: Analizador = sesión principal con Gemini Carbon (High); subagentes en `~/.gemini/config/agents/` con niveles `pro` (planificador, revisor) y `flash` (ejecutor); reglas en `~/.gemini/GEMINI.md`. `~/.claude/CLAUDE.md` lleva la tabla completa de roles. Extiende SG-24. | El usuario usa Codex CLI y Antigravity además de Claude y pidió homologar los roles («configura ambos»; cambio del modelo por defecto aprobado). |
| SG-27 | aprobada | 2026-12-19 | `consolidar-sesion-proyecto` registra el último commit verificado, indica que la consolidación va en el commit siguiente y deja el envío al remoto como próxima acción; no afirma un estado del remoto que ese envío dejará obsoleto. Regla en `references/principios-y-reglas.md` (commit `ab96980`). | La prueba del flujo de cierre en `mgtr-ti-tesis-v43` encontró un traspaso que daba por pendiente un push ya hecho. El usuario aprobó el ajuste («ajusta consolidar-sesion-proyecto»). |

## Dominio Oracle DBA (2026-12-24)

| ID | Estado | Fecha | Decisión | Motivo |
|---|---|---|---|---|
| SG-28 | aprobada | 2026-12-24 | Se crea el dominio `skills/oracle-dba-admin/` para operar y diagnosticar Oracle 19c en producción: ocho áreas (instalación y actualización, administración, respaldo y recuperación, multitenant, ASM, rendimiento, Data Guard y RAC), con redacción propia a partir de los libros oficiales 19c, que quedan fuera del repositorio. Los cursos 12c no son fuente de contenido; Seguridad no es un área. Diseño en `docs/superpowers/specs/2026-12-24-oracle-dba-admin-design.md`. | El usuario opera bases 19c en producción, pidió usar la documentación oficial, fijó las ocho áreas y aprobó el diseño («apruebo el diseño, prepara el plan y genera los módulos»). |

## Skill de enfoque (2026-12-27 y 2026-12-28)

| ID | Estado | Fecha | Decisión | Motivo |
|---|---|---|---|---|
| SG-29 | aprobada; ruta del tablero reemplazada por SG-34 | 2026-12-27 | Se agrega la skill global `enfocar-tareas-proyecto`, que mantiene el foco durante el trabajo con un tablero en `docs/BOARD.md` del proyecto; quedan 11 skills globales. Trabaja por ciclos (objetivo, pocas tareas, una en curso, cierre con evidencia y bandeja) y para llevar el tablero escribe solo en ese archivo. `retomar-sesion-proyecto` sigue a cargo de cargar el contexto y las decisiones, y `PLAN.md` sigue siendo el plan canónico (SG-06). | El usuario trabaja solo y quiere cerrar pendientes sin perder el foco ni la motivación; propuso el tablero y lo aprobó («sí, reescribe la skill con el tablero en docs/BOARD.md»). |
| SG-30 | aprobada | 2026-12-27 | La skill se publica por separado, en una rama con PR (PR #4), sin incluir los commits de `oracle-dba-admin`. No resuelve si ese dominio se publica. | La publicación del dominio Oracle sigue pendiente de decisión. Pedido expreso del usuario («sube solo la skill en una rama con PR»). |
| SG-31 | aprobada; ruta del tablero reemplazada por SG-34 | 2026-12-27 | `retomar-sesion-proyecto` y `consolidar-sesion-proyecto` leen `docs/BOARD.md` cuando existe. La primera propone continuar la tarea en curso; la segunda lleva las tareas abiertas y bloqueadas a `HANDOFF.md`. El tablero es opcional y solo lo escribe `enfocar-tareas-proyecto`. Extiende SG-29. | Que el tablero no se pierda de vista entre sesiones. Pedido expreso del usuario («haz que retomar y consolidar lean docs/BOARD.md»). |
| SG-32 | aprobada | 2026-12-27 | Se publica el dominio `skills/oracle-dba-admin/` con el push de `main`. Cierra lo que SG-30 dejó sin resolver. No se verificó la licencia de Oracle ni se hizo un muestreo completo de copia. | Pedido expreso del usuario, informado de ese riesgo («considera el dominio de oracle, no lo dejes fuera en el push»). |
| SG-33 | aprobada; ruta del tablero reemplazada por SG-34 | 2026-12-27 | Se agrega la skill global `mostrar-tablero-proyecto`, que genera `docs/BOARD.html`, un Kanban de solo lectura, desde `docs/BOARD.md` y el historial de Git; quedan 12 skills globales. Las tareas se siguen registrando solo en `docs/BOARD.md`. `enfocar-tareas-proyecto` conserva las tareas terminadas y su evidencia bajo cada ciclo cerrado. Extiende SG-29. | El usuario pidió un Kanban en HTML para revisar sus proyectos, reutilizable como skill, y aprobó el resultado («sí, copia la skill al repositorio y ajusta enfocar-tareas-proyecto»). |
| SG-34 | aprobada | 2026-12-28 | El tablero de las skills globales pasa por defecto a `docs/seguimiento/BOARD.md`, con `BOARD.html` a su lado. Los proyectos que lo tienen en `docs/BOARD.md` siguen usando esa ruta y no se crea otro. Commits `73db2db` y `eb1ce77`. Reemplaza la ruta fijada en SG-29, SG-31 y SG-33; el resto de esas decisiones sigue vigente. | El usuario autorizó publicar el cambio («sí, ejecuta el precheck y sube el commit») y consolidarlo. El motivo de la nueva ruta no consta en los commits. |

## Propuestas sin aprobación explícita (el usuario no las contradijo)

- El script de sincronización usa por defecto `~/.claude/skills` y `~/.agents/skills`; `~/.codex/skills` ya no es destino.
- Nombre sugerido para planes secundarios: `<topic>-plan.md`.

## Compatibilidad y evidencia

- La comprobación de hashes demuestra identidad de copias, no activación funcional por sí sola.
- El CLI no ofrece una señal independiente y autoritativa de selección automática de skills; no debe presentarse como evidencia de activación automática.
- Las rutas por agente (documentación oficial, 2026-10-22) no se comprobaron por ejecución. La documentación de Gemini CLI indica un reemplazo por otro CLI para ciertos planes; sus rutas en ese caso no están verificadas.
- T05 probó localizar el dominio desde un directorio externo, pero no aisló completamente la memoria global.
- El retiro de IS-06B se respaldó con manifiesto SHA-256 y una restauración simulada verificada. El riesgo de consumidores externos no observables permanece.

## Conservación del trabajo previo

Ninguna limpieza, reversión global o normalización general queda autorizada por estas decisiones, salvo las acotadas en SG-04.
