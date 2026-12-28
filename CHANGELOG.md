# Changelog

Registrar cambios públicos o cambios verificables de comportamiento o documentación. No registrar comandos transitorios, estados de chat ni auditorías sin efecto documentado.

## [Unreleased]

### Added

- `skills/academia/tesis-mti/`: integración de los once módulos MTI, con historial y procedencia conservados.
- `skills/academia/evaluacion-cruzada-tesis/`: preparación neutral de revisión integral por otros LLM y contraste posterior de informes independientes.
- `skills/ingenieria-software/estructura_proyecto_reglas.md`: estructura mínima de directorios para proyectos app, web y data (`app`, `data`, `docs`, `src`, `tests`, `logs`, `prompts`, `input`, `output`, `images`), enrutada desde el README del dominio.

- Dominio `skills/skill-globales/`: fuente única de las skills globales que todo agente debe tener (8 skills), con `README.md` y el script `sincronizar_skills_en_proyecto.ps1`, que las copia a `.agents/`, `.claude/` y `.gemini/` (versionadas) o al perfil de usuario.
- Skill `alinear-rectores-proyecto`: detecta y alinea los archivos rectores con los cambios desde el último corte, antes de consolidar la sesión.
- Skill global `enfocar-tareas-proyecto`: mantiene el foco durante el trabajo con un tablero en `docs/BOARD.md` (un objetivo por ciclo, pocas tareas, una en curso, cierre con evidencia y bandeja para lo nuevo). El README de `skill-globales` la registra y la delimita frente a `retomar-sesion-proyecto`.
- Skill global `mostrar-tablero-proyecto`: genera `docs/BOARD.html`, un Kanban de solo lectura con la sesión del día y las columnas backlog, pendientes, en proceso, bloqueadas y terminadas, a partir de `docs/BOARD.md` y del historial de Git. Incluye un script de Python sin dependencias y sus pruebas. Si el proyecto guarda el tablero en `docs/seguimiento/BOARD.md`, usa esa ruta y deja `BOARD.html` a su lado.
- `.editorconfig` y `.gitattributes` (LF y UTF-8 sin BOM) y la sección «Flujo de cierre» en `AGENTS.md`.
- `.gitignore` en la raíz (secretos y configuración local, artefactos generados, bases locales, entornos, herramientas locales y archivos del sistema).
- Dominio `skills/emprendimiento/`: enrutador y cinco skills (descubrir oportunidad, evaluar monetización de corto plazo y negocio de mediano plazo, validar oportunidad comercial y definir MVP), cada una con formato de salida.
- Skills globales `grill-me`, `playwright`, `reverse-engineer-anything`, `find-skills`, `extraer-base-proyecto` y `ponytail` en `skills/skill-globales/`.
- Dominio `skills/arquitectura-soluciones/`: README, base, cuatro módulos (negocio y requisitos, alternativas y decisión, integración y datos, vistas y documentación) y checklist de revisión.
- Dominio `skills/oracle-dba-admin/`: operación y diagnóstico de Oracle Database 19c en producción. README (router), base, checklist de cambio y ocho módulos (instalación y actualización, administración, respaldo y recuperación, multitenant, ASM, rendimiento, Data Guard y RAC), redactados a partir de la documentación oficial 19c. Validación estática y revisión por agente; los comandos no se han ejecutado contra una base.

### Changed

- El tablero de las skills globales pasa por defecto a `docs/seguimiento/BOARD.md`: `enfocar-tareas-proyecto` lo crea ahí, y `retomar-sesion-proyecto`, `consolidar-sesion-proyecto` y `mostrar-tablero-proyecto` lo leen ahí; los proyectos que aún lo tienen en `docs/BOARD.md` siguen usando esa ruta.
- `academia` se organiza por tareas en `notebooks/`, `tesis-mti/` y `evaluacion-cruzada-tesis/`; el router distingue sus bases y condiciones de carga.
- Las instrucciones existentes de notebooks se trasladan a `academia/notebooks/` y se actualizan las referencias activas del README raíz.

- Las skills globales se movieron desde `examples/` a `skills/skill-globales/`; su contenido es agnóstico a proveedores y herramientas.
- `auditar-contratos-proyecto` incorpora contratos rectores de continuidad por nivel, nombres en inglés y criterio de terminaciones de línea; `planificar-cambios` fija `PLAN.md` como plan canónico; `retomar-sesion-proyecto`, `consolidar-sesion-proyecto` y `precheck-publica-repo` cierran huecos de fechas, historial y carpetas de agentes.
- `README.md` incluye `skill-globales` en la lista de dominios y en la estructura; `examples/README.md` y el README de `precheck-publica-repo` apuntan a la nueva ubicación.
- `docs/archivados/` se agrega a `.gitignore` y se quita del índice: el material histórico queda solo en el equipo local. Se eliminaron `docs/archivados/eliminar/` y `docs/archivados/sesiones/`, y las rutas de usuario y un correo personal se depuraron del árbol (el historial ya publicado los conserva).
- Actualización de documentación y prompts del workflow por dominio, con separación Planner → Executor → Validator.
- Normalización de los archivos Markdown del proyecto a finales de línea LF. La ejecución documentada se encuentra en `docs/dominios/vision-computadora/normalizacion_markdown_lf_20260910.md`.
- `geoespacial`: los ocho skills llevan frontmatter (`name`, `description`); los conceptos de `catalogos-stac` pasan a `references/`.
- `planificar-cambios`, `consolidar-sesion-proyecto` y `reverse-engineer-anything` se dividen en un `SKILL.md` breve y archivos en `references/` o `assets/`.
- `precheck-publica-repo`, `retomar-sesion-proyecto` y `planificar-cambios` citan el archivo de instrucciones del proyecto (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`); `playwright` usa `SKILL_DIR` y `grill-me` aísla su adaptación de cliente en `references/codex.md`.
- `consolidar-sesion-proyecto` incorpora la modalidad PUNTUAL para registrar una decisión durante la sesión.
- `retomar-sesion-proyecto` y `consolidar-sesion-proyecto` leen el tablero opcional `docs/BOARD.md`: la primera propone continuar la tarea en curso y la segunda lleva las tareas abiertas y bloqueadas a `HANDOFF.md`. Ninguna lo modifica.
- `enfocar-tareas-proyecto` conserva, al cerrar un ciclo, las tareas terminadas y su evidencia como subviñetas en «Ciclos cerrados».
- Mejoras de la auditoría de skills (`docs/plans/PLAN_mejoras_auditoria_skills.md`): `grill-me` se reescribe en inglés, sin licencia incrustada y respetando las reglas de autorización del proyecto, y lleva los campos de su herramienta de preguntas a `references/codex.md`; `ingenieria-software`, `descubrir-definir-proyecto` y `retomar-sesion-proyecto` precisan cuándo usarlas; `consolidar-sesion-proyecto` quita `model: sonnet`; `playwright` elimina la instalación duplicada y la convención de otro repositorio y define su salida; `reverse-engineer-anything` une sus enrutadores, define REA, define su salida y separa `references/offline-artifact-formats.md`; `extraer-base-proyecto` estructura sus pasos y define su salida.
- `geoespacial`: las ocho skills quitan `## Propósito` y `## USAR CUANDO`, que repetían el `description`; los ejemplos de Chile e incendios pasan a `references/` de `analisis-espaciotemporal`, `preparacion-datos-geoespaciales` y `teledeteccion-optica`; `teledeteccion-optica` resume sus índices en una tabla y `catalogos-stac` usa `items()`.
- `prompts/` se reorganiza: los prompts del workflow por fase y su guía pasan a `prompts/ajusta-skills/`; `prompts/archivados/auditoria-dominios/` pasa a `prompts/audita-dominios/`, `prompts/auditoria/` a `prompts/audita-skills/` y `prompts/archivados/auditoria-varios/` a `prompts/audita-skills2/`. `AGENTS.md`, `README.md` y la guía citan las nuevas rutas.
- `AGENTS.md` define cuatro roles independientes del proveedor (Analizador/Diseñador, Planificador, Ejecutor y Revisor/Verificador) en lugar de tres; el modelo de cada rol se asigna en la configuración de cada herramienta. `workflows/workflow_skills_dominio_v1.1.md` y `prompts/ajusta-skills/GUIA_EJECUCION_PROMPTS.md` usan los nuevos roles.
- `.gitignore` ignora `setup-skills/`.
- `operaciones-tecnologia/bases_datos_operacion_reglas.md` remite a `oracle-dba-admin` para administración y diagnóstico DBA de Oracle 19c; `README.md` lista el dominio nuevo.
- `.gitignore` ignora `.claude/settings.json`, configuración local del agente.
- `consolidar-sesion-proyecto` registra el último commit verificado y deja el envío al remoto como próxima acción, sin afirmar un estado del remoto que ese envío dejará obsoleto.

### Removed

- Copias de las skills globales en `.agents/`, `.claude/` y `.gemini/`: el repositorio ya no las versiona; el script las genera en el perfil de usuario o en otros proyectos.
- Copia duplicada `skills/ingenieria-software/auditar-contratos-proyecto/`; la fuente única es `skills/skill-globales/auditar-contratos-proyecto/`.
- `skills/geoespacial/cr2.md`, vacío, y sus menciones.
- `CONTRIBUTING.md`, `SECURITY.md` y `examples/`, por decisión del usuario; `README.md` y `AGENTS.md` ya no los citan.
- Los 9 `agents/openai.yaml` de `skills/skill-globales/`, adaptadores de un proveedor concreto.
- Skills globales `grill-me`, `ponytail`, `find-skills`, `playwright` y `reverse-engineer-anything` de `skills/skill-globales/` y de su README.
- `prompts/mis-prompts/`, `prompts/dominios/academia/tesis-mti/historicos/` y `prompts/archivados/README.md`.

## [geoespacial-v1.0] - 2026-09-09

### Changed

- Refactorización de `geoespacial` a un router con cinco skills CORE y tres skills SPECIALIZED.
- Cierre documentado de la auditoría post-refactor y de la ejecución del dominio.

## 2026-07-07

- Normalizacion general de los 18 dominios bajo `skills/`.
- Incorporacion de README por dominio con descripcion, mapa de archivos, recomendacion de uso y principios.
- Refuerzo de dominios tecnicos: desarrollo IA, investigacion IA, vision por computadora, ciencia/ingenieria de datos, ingenieria de software, operaciones, seguridad operacional y AppSec.
- Refuerzo de dominios humanisticos y profesionales: derecho, medicina, bienestar, economia/finanzas, lenguaje, historia, filosofia, arte musical, desarrollo humano y fotografias.
- Creacion de `chatgpt` para dominios con muchos archivos o que requieren una version compacta.
- Consolidacion de criterios de prudencia para dominios sensibles: salud, bienestar, derecho, finanzas, seguridad y fotografia documental.

## 2026-07-06

- Estructura inicial del repositorio.
- Primer conjunto de dominios, instrucciones base y checklists.
