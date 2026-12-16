# CONTEXT — Estado actual del repositorio

Fecha de corte: 2026-12-15 (America/Santiago)
Repositorio: `<ruta-local>\gen-ai-skills-root\gen-ai-skills`. `origin/main` está en `48471a9` (comprobado con `git fetch` el 2026-12-15). La rama local `alinea-rectores-20261215` tiene dos commits más, `22283d7` y `b516182`, sin subir (`git log origin/main..HEAD`; `origin/main` no se volvió a consultar con `git fetch`). El árbol de trabajo tiene cambios sin commit (ver «Estado del árbol de trabajo»).

## Proyecto activo

Biblioteca modular de instrucciones para asistentes de IA, con dominios bajo `skills/` y, además, las skills globales que todo agente debe tener, en `skills/skill-globales/` (fuente única). La fuente técnica rectora de ingeniería sigue siendo `skills/ingenieria-software/`. La integración `IS-GLOBAL-20261011` está cerrada (plan en `docs/archivados/`, solo local; ver SG-10).

## Estado técnico

- Hay 15 skills globales en `skills/skill-globales/`, listadas en su `README.md` (SG-15): `alinear-rectores-proyecto`, `auditar-contratos-proyecto`, `auditoria-software`, `consolidar-sesion-proyecto`, `descubrir-definir-proyecto`, `extraer-base-proyecto`, `find-skills`, `grill-me`, `ingenieria-software`, `planificar-cambios`, `playwright`, `ponytail`, `precheck-publica-repo`, `retomar-sesion-proyecto` y `reverse-engineer-anything`.
- El repositorio no versiona copias de las skills (SG-13): `.agents/`, `.claude/` y `.gemini/` se eliminaron en `22283d7`. `sincronizar_skills_en_proyecto.ps1` copia la fuente al perfil de usuario o a otros proyectos.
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
- Rectores alineados con `alinear-rectores-proyecto`: para `b516182`, `CHANGELOG.md` y `grill-me/README.md` (licencia solo en `LICENSE`, activación por `description` y procedencia sin historia git). Antes, en `22283d7`: `CHANGELOG.md` (entradas del plan y sección Removed), `README.md`, `AGENTS.md` (sin copias versionadas), `skills/skill-globales/README.md` (15 skills) y `skills/skill-globales/grill-me/README.md` (instalación por el script).
- Auditoría de skills del 2026-12-15 en `docs/auditoria/auditoria_skills_20261215.md` y `.html` (sin seguimiento en Git): ranking de 30 skills, hallazgos transversales y plan de mejora en su sección 4. Su puntaje corresponde al estado previo a `b516182`.
- `docs/plans/PLAN_mejoras_auditoria_skills.md` se ejecutó (P01–P05 y P07–P13, SG-17) en el commit `b516182`. Sus resultados:
  - `grill-me/SKILL.md` reescrito en inglés (69 líneas), sin licencia incrustada y sujeto a las reglas de autorización del proyecto; los campos de la herramienta de preguntas están en `references/codex.md`;
  - disparos precisados en `ingenieria-software`, `descubrir-definir-proyecto` y `retomar-sesion-proyecto`;
  - sin `model: sonnet` en `consolidar-sesion-proyecto` y sin la convención «in this repo» en `playwright`;
  - las 8 skills de `geoespacial` sin `## Propósito` ni `## USAR CUANDO`; los ejemplos de Chile e incendios en `references/` de `analisis-espaciotemporal`, `preparacion-datos-geoespaciales` y `teledeteccion-optica`;
  - `reverse-engineer-anything` con un solo enrutador, REA definido, sección de salida y `references/offline-artifact-formats.md`;
  - `playwright` y `extraer-base-proyecto` con sección de salida; `catalogos-stac` usa `items()`.
- La verificación P13 de ese plan dio `TOTAL OK (24 archivos)` y `git diff --check` limpio. Es estática; no hay validación funcional de las skills.
- Siguen 9 archivos `agents/openai.yaml` en `skills/skill-globales/` (P06 no autorizado).
- Dominio `skills/academia/` reorganizado por tareas (SG-12): `notebooks/`, `tesis-mti/` y `evaluacion-cruzada-tesis/`. Está commiteado en `22283d7`. El validador oficial de skills no se pudo ejecutar y no hay ensayo con una tesis real (`docs/migraciones/academia/PLAN.md`).
- Regla `skills/ingenieria-software/estructura_proyecto_reglas.md` (SG-11), commiteada en `22283d7`.
- `VERSION` (sin seguimiento en Git) contiene `v0.10.1`. `CHANGELOG.md` mantiene los cambios bajo `[Unreleased]`.
- Perfil de usuario sincronizado el 2026-12-15 con `sincronizar_skills_en_proyecto.ps1 -Force` en `~/.claude/skills` y `~/.agents/skills`: una segunda ejecución dio «igual» en las 30 copias (15 por destino). Incluye los cambios de origen no verificado del árbol de trabajo (ver abajo). `~/.gemini/skills` no se sincronizó.

## Evidencia operativa vigente

- Respaldo previo al plan de actualización: `<ruta-local>\gen-ai-skills-root\respaldo\skills-actualizacion_20261215\`, fuera del repositorio. Contiene `skills/skill-globales`, `skills/geoespacial`, `skills/emprendimiento`, la copia eliminada de `auditar-contratos-proyecto`, las antiguas `.agents/`, `.claude/` y `.gemini/` y el `.git` original de `grill-me`. Se verificó con `diff -r` antes de borrar.
- Respaldo de IS-06B: `~/.codex\backups\IS-GLOBAL-20261011\IS-06B-backup-20261011T211024\`, con `manifest.json`.
- Respaldo previo al plan de mejoras: `<ruta-local>\gen-ai-skills-root\respaldo\skills-auditoria_20261215\`, con `skills/skill-globales` y `skills/geoespacial`, verificado con `diff -r`.
- Respaldos de las copias reemplazadas del perfil en `~/.claude/skills/.skill-sync/` y `~/.agents/skills/.skill-sync/`. En `~/.claude/skills/.skill-sync/415c53770e4948e0933848bdf94d9fe5` queda un directorio de trabajo de una sincronización interrumpida por «acceso denegado» y repetida con éxito; no afecta a las skills.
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

Sin commit (`git status`, 2026-12-15):

- **Modificados:** `docs/CONTEXT.md`, `docs/DECISIONS.md`, `docs/HANDOFF.md` (esta consolidación); `skills/skill-globales/alinear-rectores-proyecto/SKILL.md`, `auditar-contratos-proyecto/SKILL.md` y su `references/matriz_contratos.md`, `ingenieria-software/SKILL.md` (paso 5 de su procedimiento) y `sincronizar_skills_en_proyecto.ps1` (90 inserciones y 32 eliminaciones). El origen de esos cinco cambios es anterior a esta sesión y no está verificado.
- **Borrados en disco, sin causa conocida:** `CONTRIBUTING.md`, `SECURITY.md` y todo `examples/` (incluido `examples/playwright/`). No los borró ninguna acción de esta sesión; `README.md` y `AGENTS.md` siguen citando `CONTRIBUTING.md` y `SECURITY.md`. Se recuperan con `git restore`.
- **Sin seguimiento:** `VERSION`, `docs/auditoria/`, `docs/migraciones/`, `prompts/auditoria/` y `prompts/dominios/`.
- **En disco con CRLF**, aunque en el índice están en LF: los archivos de `playwright` (`LICENSE.txt`, `NOTICE.txt`, `agents/openai.yaml`, el `.svg` y el `.sh`), `grill-me/LICENSE` y `ponytail/SKILL.md`.
