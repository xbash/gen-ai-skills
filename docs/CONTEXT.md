# CONTEXT — Estado actual del repositorio

Fecha de corte: 2026-12-27 (America/Santiago)
Repositorio: `<ruta-local>\gen-ai-skills-root\gen-ai-skills`. Rama `main`; último commit verificado `ca66b82` (skill del tablero, SG-33); esta consolidación va en el commit siguiente (`docs/HANDOFF.md`). El PR #4 (rama `skill-enfocar-tareas-proyecto`, commits `7b154d5` y `977090c`) se fusionó el 2026-12-27 con merge commit `08a6e3b` y publicó solo la skill `enfocar-tareas-proyecto`; la rama se borró en local y en GitHub. Esos dos commits son copias (cherry-pick) de `9364722` y `8b1815e`, por lo que en `main` local la skill aparece dos veces en el historial con el mismo contenido. El PR #3 (rama `arquitectura-soluciones-roles`, commits `c2a69ce` y `13ed1a3`) se fusionó con merge commit `b4c9b2f`, que conserva sus hashes; la rama se borró en local y en GitHub. `04294d7` ignora `.claude/settings.json` (SG-25) y `4e61601` lo registra en `CHANGELOG.md`; `7adcb7a` consolida la homologación de roles y `3082c8d` corrige en `docs/HANDOFF.md` la nota sobre CRLF; `c704d03` consolida las pruebas de los subagentes y `ab96980` agrega a `consolidar-sesion-proyecto` la regla del envío al remoto (SG-27). El PR #2 se fusionó por rebase el 2026-12-16: `22283d7`, `b516182`, `87656e5` y `65ffaaa` pasaron a `ca98fdc`, `672500f`, `91cf0a2` y `121fabc`.

## Proyecto activo

Biblioteca modular de instrucciones para asistentes de IA, con dominios bajo `skills/` y, además, las skills globales que todo agente debe tener, en `skills/skill-globales/` (fuente única). La fuente técnica rectora de ingeniería sigue siendo `skills/ingenieria-software/`. La integración `IS-GLOBAL-20261011` está cerrada (plan en `docs/archivados/`, solo local; ver SG-10).

## Estado técnico

- Hay 12 skills globales en `skills/skill-globales/`, listadas en su `README.md` (SG-15, SG-22, SG-29, SG-33): `alinear-rectores-proyecto`, `auditar-contratos-proyecto`, `auditoria-software`, `consolidar-sesion-proyecto`, `descubrir-definir-proyecto`, `enfocar-tareas-proyecto`, `extraer-base-proyecto`, `ingenieria-software`, `mostrar-tablero-proyecto`, `planificar-cambios`, `precheck-publica-repo` y `retomar-sesion-proyecto`. `grill-me`, `ponytail`, `find-skills`, `playwright` y `reverse-engineer-anything` se retiraron en `c2a69ce`; los resultados de los planes descritos abajo que las mencionan son históricos. `consolidar-sesion-proyecto` deja el envío al remoto como próxima acción, no como estado (SG-27, `references/principios-y-reglas.md`).
- `enfocar-tareas-proyecto` (SG-29, `8b1815e`) mantiene un tablero en `docs/BOARD.md` del proyecto en que se usa: un objetivo por ciclo, de tres a cinco tareas, una en curso, cierre con evidencia y bandeja para lo nuevo. Un agente simuló un ciclo de seis turnos en un proyecto desechable: no cerró una tarea que se dio por terminada sin estarlo y envió la idea nueva a la bandeja. Después se precisaron frases de la skill y la simulación no se repitió. Cinco proyectos tienen tablero y en uno se cerró un ciclo completo (2026-12-27); no se comprobó su activación automática. Desde `ca66b82` conserva las tareas terminadas bajo cada ciclo cerrado (SG-33), sin uso todavía en un cierre. `retomar-sesion-proyecto` y `consolidar-sesion-proyecto` leen `docs/BOARD.md` si existe y no lo modifican (SG-31, `e863d59`); `consolidar-sesion-proyecto` ya recogió un tablero abierto en un proyecto real; `retomar-sesion-proyecto` solo tiene comprobación estática. Este repositorio no tiene tablero.
- `mostrar-tablero-proyecto` (SG-33, `ca66b82`): `scripts/tablero.py` lee `docs/BOARD.md` y Git y escribe solo `docs/BOARD.html`, sin red ni paquetes; avisa de lo que no calza con el formato. `scripts/probar_tablero.py` pasa 10 de 10 (Python 3.12, Windows). Los tableros de cinco proyectos se leyeron completos y sin avisos; el HTML se generó y revisó en navegador en uno. Sin probar en otros sistemas, con Python 3.10 ni desde Codex CLI o Antigravity.
- Dominio `skills/arquitectura-soluciones/` (SG-20, commit `c2a69ce`): README, base, cuatro módulos y checklist. Comprobación estática: rutas citadas existentes, LF, sin BOM ni espacios finales. Sin validación funcional.
- Dominio `skills/oracle-dba-admin/` (SG-28, commit `e28f0d2`): README (router), `instrucciones_base_oracle.md`, `checklist_cambio_oracle.md` y ocho módulos `*_reglas.md`. Comprobación estática: enlaces, LF, sin BOM ni espacios finales; las vistas y paquetes citados aparecen en el texto de los libros salvo `dba_feature_usage_statistics` y `dba_scheduler_job_log` (el libro escribe `*_SCHEDULER_JOB_LOG`). Un revisor en solo lectura dio `CONDICIONADO` en dos pasadas; las condiciones R1 y R2 de la segunda se corrigieron y solo se comprobó su formato. Varios módulos superan las 300 líneas orientativas del diseño. Ningún comando se ejecutó contra una base Oracle. Los libros 19c (13 PDF) están fuera del repositorio. `README.md` y `skills/operaciones-tecnologia/bases_datos_operacion_reglas.md` remiten al dominio y `CHANGELOG.md` lo registra bajo `[Unreleased]`. El diseño (aprobado) y el plan están en `docs/superpowers/`, con la ruta de los libros anonimizada.
- `prompts/` se organiza en `ajusta-skills/`, `audita-dominios/`, `audita-skills/` y `audita-skills2/` (SG-21, commit `c2a69ce`); `AGENTS.md`, `README.md`, la guía y dos `paso0-inicio-router.md` citan las rutas nuevas.
- Roles de trabajo (SG-24): `AGENTS.md` define cuatro roles agnósticos y el workflow v1.1 y su guía los usan. Fuera del repositorio, `~/.claude/CLAUDE.md` lleva la tabla completa y asigna los modelos de Claude, y `~/.claude/agents/` contiene `planificador`, `ejecutor` y `revisor`; Claude Code los listó como tipos de agente disponibles. Homologación en Codex CLI y Antigravity (SG-26): `~/.codex/AGENTS.md`, `~/.codex/agents/*.toml` (TOML validado con `tomllib`), `~/.codex/config.toml` con `gpt-6.3-astra`/`high` (respaldo `config.toml.bak-20261219`), `~/.gemini/GEMINI.md`, `~/.gemini/config/agents/*.md` y `~/.gemini/antigravity-cli/settings.json` con `"Gemini Carbon (High)"`. En Claude Code los tres subagentes se probaron el 2026-12-19 con tareas cortas reales: `planificador` entregó un plan sin editar archivos (aplicar los roles en `buscador-normas`); `revisor` revisó ese cambio en solo lectura, dio `CONDICIONADO` con tres hallazgos y, tras corregirlos, `APROBADO`; `ejecutor` aplicó la corrección de `3082c8d` y sus cinco verificaciones, comprobadas después por la sesión principal. No se comprobó qué modelo concreto ejecutó cada subagente. En Codex CLI y Antigravity no se han probado.
- El repositorio no versiona copias de las skills (SG-13): `.agents/`, `.claude/` y `.gemini/` se eliminaron en `ca98fdc`. `sincronizar_skills_en_proyecto.ps1` copia la fuente al perfil de usuario o a otros proyectos.
- `docs/plans/PLAN_actualizacion_skills.md` se ejecutó completo (P01–P13, SG-16) y está en `main` (PR #1, fusionado por rebase el 2026-12-15; commits `061e5b9` y `48471a9`). Sus resultados:
  - frontmatter (`name`, `description`) en los 8 skills de `geoespacial`;
  - eliminada la copia duplicada `skills/ingenieria-software/auditar-contratos-proyecto/`;
  - referencias agnósticas al archivo de instrucciones del proyecto en `precheck-publica-repo`, `retomar-sesion-proyecto` y `planificar-cambios`;
  - `playwright` usa `SKILL_DIR`;
  - `grill-me` aísla su adaptación de cliente en `references/codex.md`;
  - `planificar-cambios` (73 líneas), `consolidar-sesion-proyecto` (75) y `reverse-engineer-anything` (47) divididos en `references/` y `assets/`;
  - formato de salida en los 6 skills de `emprendimiento/`;
  - `find-skills` reducido a flujo y caso sin resultados.
- La verificación global P13 del plan fue estática y cubrió los dominios que el plan editó (`geoespacial`, `emprendimiento` y `skill-globales`): todos sus `SKILL.md` tienen frontmatter, no queda `request_user_input`, `CODEX_HOME` ni `AskUserQuestion` en ningún `SKILL.md` de `skill-globales`, se cumplen los límites de líneas y no hay enlaces rotos a `references/` ni a `assets/`. No hay validación funcional de las skills.
- Rectores alineados con `alinear-rectores-proyecto` el 2026-12-18/19 (ALR-01 a ALR-11, commit `c2a69ce`): `CHANGELOG.md`, `AGENTS.md`, `README.md`, `skills/skill-globales/README.md`, `workflows/workflow_skills_dominio_v1.1.md`, `prompts/ajusta-skills/GUIA_EJECUCION_PROMPTS.md` y los dos `paso0-inicio-router.md`. Antes, para `672500f`, `CHANGELOG.md` y `grill-me/README.md` (licencia solo en `LICENSE`, activación por `description` y procedencia sin historia git). Antes, en `ca98fdc`: `CHANGELOG.md` (entradas del plan y sección Removed), `README.md`, `AGENTS.md` (sin copias versionadas), `skills/skill-globales/README.md` (15 skills) y `skills/skill-globales/grill-me/README.md` (instalación por el script).
- Auditoría de skills del 2026-12-15 en `docs/auditoria/auditoria_skills_20261215.md` y `.html` (versionada en `121fabc`, SG-18): ranking de 30 skills, hallazgos transversales y plan de mejora en su sección 4. Su puntaje corresponde al estado previo a `672500f`.
- `docs/plans/PLAN_mejoras_auditoria_skills.md` se ejecutó (P01–P05 y P07–P13, SG-17) en el commit `672500f`. Sus resultados:
  - `grill-me/SKILL.md` reescrito en inglés (69 líneas), sin licencia incrustada y sujeto a las reglas de autorización del proyecto; los campos de la herramienta de preguntas están en `references/codex.md`;
  - disparos precisados en `ingenieria-software`, `descubrir-definir-proyecto` y `retomar-sesion-proyecto`;
  - sin `model: sonnet` en `consolidar-sesion-proyecto` y sin la convención «in this repo» en `playwright`;
  - las 8 skills de `geoespacial` sin `## Propósito` ni `## USAR CUANDO`; los ejemplos de Chile e incendios en `references/` de `analisis-espaciotemporal`, `preparacion-datos-geoespaciales` y `teledeteccion-optica`;
  - `reverse-engineer-anything` con un solo enrutador, REA definido, sección de salida y `references/offline-artifact-formats.md`;
  - `playwright` y `extraer-base-proyecto` con sección de salida; `catalogos-stac` usa `items()`.
- La verificación P13 de ese plan dio `TOTAL OK (24 archivos)` y `git diff --check` limpio. Es estática; no hay validación funcional de las skills.
- Los 9 `agents/openai.yaml` de `skills/skill-globales/` se eliminaron (P06, SG-19); ninguna skill global tiene carpeta `agents/`.
- Dominio `skills/academia/` reorganizado por tareas (SG-12): `notebooks/`, `tesis-mti/` y `evaluacion-cruzada-tesis/`. Está commiteado en `ca98fdc`. El validador oficial de skills no se pudo ejecutar y no hay ensayo con una tesis real (`docs/migraciones/academia/PLAN.md`).
- Regla `skills/ingenieria-software/estructura_proyecto_reglas.md` (SG-11), commiteada en `ca98fdc`.
- `VERSION` (versionado en `121fabc`) contiene `v0.10.1`. `CHANGELOG.md` mantiene los cambios bajo `[Unreleased]`.
- Perfil de usuario sincronizado el 2026-12-27 con `sincronizar_skills_en_proyecto.ps1 -Force` en `~/.claude/skills` y `~/.agents/skills` (destinos por defecto) y, con `-Destinos "$HOME\.gemini\skills"`, en `~/.gemini/skills`. La última sincronización, con el contenido de `ca66b82`, cambió `enfocar-tareas-proyecto` y agregó `mostrar-tablero-proyecto`; una segunda ejecución dio «igual» en las 36 copias (12 por destino). El script solo recorre las skills de la fuente: de las cinco retiradas, `grill-me` y `ponytail` siguen en `~/.claude/skills` y `~/.agents/skills` (pendiente de decisión). Gemini CLI encuentra cada skill en `~/.gemini/skills` y en `~/.agents/skills`; qué copia carga no se comprobó (`/skills list`).

## Evidencia operativa vigente

- Respaldo previo al plan de actualización: `<ruta-local>\gen-ai-skills-root\respaldo\skills-actualizacion_20261215\`, fuera del repositorio. Contiene `skills/skill-globales`, `skills/geoespacial`, `skills/emprendimiento`, la copia eliminada de `auditar-contratos-proyecto`, las antiguas `.agents/`, `.claude/` y `.gemini/` y el `.git` original de `grill-me`. Se verificó con `diff -r` antes de borrar.
- Respaldo de IS-06B: `~/.codex\backups\IS-GLOBAL-20261011\IS-06B-backup-20261011T211024\`, con `manifest.json`.
- Respaldo previo al plan de mejoras: `<ruta-local>\gen-ai-skills-root\respaldo\skills-auditoria_20261215\`, con `skills/skill-globales` y `skills/geoespacial`, verificado con `diff -r`.
- Respaldos de las copias reemplazadas del perfil en `.skill-sync/` dentro de `~/.claude/skills/`, `~/.agents/skills/` y `~/.gemini/skills/`. En `~/.claude/skills/.skill-sync/415c53770e4948e0933848bdf94d9fe5` queda un directorio de trabajo de una sincronización interrumpida por «acceso denegado» y repetida con éxito; no afecta a las skills.
- Registros de planificación en `logs/planificacion.jsonl`, con las entradas de `PLAN_actualizacion_skills` y `PLAN_mejoras_auditoria_skills`.

## Límites y restricciones

- Las rutas de skills por agente provienen de documentación oficial (2026-10-22) y no se comprobaron por ejecución.
- `docs/archivados/` se ignora en `.gitignore` y existe solo en el equipo local (SG-10).
- El repositorio es público (`github.com/xbash/gen-ai-skills`).
- Formato: LF siempre, UTF-8 sin BOM, newline final y sin espacios finales.
- Los archivos Markdown rectores llevan nombre en inglés; `PLAN.md` es el plan canónico.
- Las skills globales se editan solo en `skills/skill-globales/` y luego se sincronizan al perfil de usuario o a otros proyectos.
- El cierre de un conjunto de cambios sigue el «Flujo de cierre» de `AGENTS.md`. `AGENTS.md` exige autorización explícita para staging, commit, push, movimientos o eliminaciones.

## Estado del árbol de trabajo

`git status` (2026-12-27): limpio en `ca66b82`, además de esta consolidación. La rama local `skill-mostrar-tablero-proyecto`, ya integrada en `main`, sigue sin borrar.

- El archivo local `auditoria_skill_mrti_resultado.md` (SG-18) ya no existe en disco.
- **Ignorados:** `setup-skills/` (SG-23) y `.claude/settings.json` y `settings.local.json` (SG-25).
- **En disco con CRLF**, aunque en el índice están en LF (`git ls-files --eol`): `LICENSE` y `VERSION`.
- Las menciones a `SECURITY.md` o `CONTRIBUTING.md` que quedan en otras skills se refieren al proyecto revisado, no a este repositorio (SG-18).
