# HANDOFF — Punto de entrada para la siguiente sesión

Fecha de corte: 2026-12-19 (America/Santiago)
Repositorio: `<ruta-local>\gen-ai-skills-root\gen-ai-skills`. Rama `arquitectura-soluciones-roles`: el trabajo está en `c2a69ce` y esta consolidación en el commit siguiente. La rama sale de `main` (`3598147`, igual a la referencia local de `origin/main`), no está publicada ni fusionada. Detalle del árbol en `docs/CONTEXT.md`.

## Estado actual

- Dominio nuevo `skills/arquitectura-soluciones/` (SG-20).
- `prompts/` reorganizado en `ajusta-skills/`, `audita-dominios/`, `audita-skills/` y `audita-skills2/` (SG-21); se eliminaron los prompts antiguos.
- Cinco skills globales retiradas; quedan 10 (SG-22). `consolidar-sesion-proyecto` vuelve a no tener `model:` (coincide con `HEAD`).
- `setup-skills/` ignorado (SG-23).
- Cuatro roles en `AGENTS.md` y en el workflow v1.1 (SG-24); subagentes `planificador`, `ejecutor` y `revisor` creados en `~/.claude/agents/`, sin probar con una tarea.
- Perfil sincronizado el 2026-12-19 en los tres destinos; segunda ejecución sin diferencias (30 copias). Reiniciar la sesión del agente para usar las copias nuevas.
- Rectores alineados (ALR-01 a ALR-11): `git grep` sin rutas antiguas de `prompts/` ni la sección «Selección eficiente», `git diff --check` limpio y LF en los archivos tocados. Solo validación estática.
- Decisiones en [DECISIONS.md](DECISIONS.md) (SG-01 a SG-24); evidencia en [CONTEXT.md](CONTEXT.md).
- Desvío del «Flujo de cierre» de `AGENTS.md`: la consolidación se redactó antes del commit del trabajo y el perfil se sincronizó después; luego se actualizó para citar `c2a69ce`. `.claude/` quedó fuera del commit.

## Al retomar

1. Leer este archivo, `docs/CONTEXT.md` y `docs/DECISIONS.md`.
2. Consultar `git status -sb`, `git log --oneline -5` y `git log origin/main..HEAD`.
3. Para sincronizar y ver las rutas por agente, `skills/skill-globales/README.md`; para el orden de cierre y los roles, las secciones «Flujo de cierre» y «Roles de trabajo y selección de modelos» de `AGENTS.md`.

## Próximas acciones

1. **`precheck-publica-repo`** sobre la rama antes de publicarla. Cierre: sin hallazgos bloqueantes.
2. **Publicar e integrar** (requiere autorización): push de `arquitectura-soluciones-roles` y fusión en `main`, por PR o avance rápido. Cierre: `main` igual a `origin/main` con ambos commits.
3. **Probar los subagentes** tras reiniciar Claude Code: una tarea corta por rol. Cierre: resultado observado.
4. **Pendiente anterior que sigue vigente:** probar el flujo `alinear-rectores-proyecto` y `consolidar-sesion-proyecto` en `mgtr-ti-root`. Cierre: resultado observado.

## Riesgos, bloqueos y discrepancias

- **Cambios previos sin revisión.** Los cambios de `alinear-rectores-proyecto`, `auditar-contratos-proyecto` y su matriz, `ingenieria-software` (paso 5) y el script `.ps1` se commitearon en `121fabc` a pedido del usuario, sin revisión de contenido en esta sesión.
- **Merge por rebase y hashes nuevos.** Los PR #1 y #2 reescribieron los commits de sus ramas (`002655e`→`69949ba`, `bcc6913`→`c994421`; `22283d7`→`ca98fdc`, `b516182`→`672500f`, `87656e5`→`91cf0a2`, `65ffaaa`→`121fabc`). Ningún archivo versionado cita ya los hashes viejos (`git grep`); solo están en el reflog.
- **CRLF en disco.** `LICENSE` y `VERSION` siguen en CRLF fuera del índice; Git los normaliza al tocarlos. Las herramientas de edición de Claude en este equipo escriben CRLF: normalizar a LF tras editar.
- **Rutas no verificadas por ejecución.** Las rutas por agente no se comprobaron ejecutando cada agente, y las de Gemini CLI bajo su reemplazo anunciado tampoco están verificadas.
- **Datos personales en el historial.** Los ya publicados siguen en el historial de `origin/main`; limpiarlo exigiría reescribirlo.
- **Material local que no se versiona.** `docs/archivados/` no se versiona, así que un clon nuevo no tiene el plan de IS-GLOBAL.
- **Prompts sin revisar.** El contenido de los prompts movidos a `prompts/audita-dominios/` y `prompts/audita-skills2/` no se revisó; solo se corrigieron las rutas a `00_iniciar_workflow_dominio.md`. `workflows/workflow_skills_dominio_v1.md` (reemplazado por v1.1) cita prompts que ya no existen en la raíz.
- **Tres destinos en el perfil.** `~/.gemini/skills` no está entre los destinos por defecto del script: tras cada cambio hay que ejecutar además `-Destinos "$HOME\.gemini\skills" -Force`, o la copia de Gemini quedará desfasada respecto de `~/.agents/skills`.
- **Precedencia por agente.** Con el mismo nombre de skill en varios niveles, cada agente resuelve la precedencia de forma distinta.

## Pendientes de decisión del usuario

- **Versión.** Si se publica una versión, decidir la fuente de verdad entre `VERSION` (`v0.10.1`) y `CHANGELOG.md` `[Unreleased]`.
- **Validación de `evaluacion-cruzada-tesis`.** Si requiere validación oficial y un ensayo con una tesis real.
- **Reglas aplicables a `skills/skill-globales/`.** Si es un dominio sujeto a las reglas de `AGENTS.md` sobre `SKILL.md`, o un caso exento (`CONTRIBUTING.md` ya no existe).
- **Dependencia diferida.** Cuándo retomar la dependencia de `ingenieria-software` y `auditoria-software` respecto de `skills/ingenieria-software/` (SG-07).
- **`~/.codex/skills`.** Cuándo retirarlo (SG-09).
- **`.claude/settings.json`.** Si se versiona, se ignora o se elimina.
- **Copias retiradas en el perfil.** Si se borran de `~/.claude/skills` y `~/.agents/skills` las copias de las cinco skills globales retiradas (algunas, como `ponytail`, también llegan por plugins). El script no las borra.
- **Roles en Gemini.** Qué modelos Gemini cumplen cada rol, tras verificar sus nombres en la documentación oficial, y si se configuran en `~/.gemini/GEMINI.md`.
- **Historial público.** Si se reescribe el historial para retirar los datos personales ya publicados (no se recomienda por defecto).
