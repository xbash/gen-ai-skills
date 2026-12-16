# HANDOFF — Punto de entrada para la siguiente sesión

Fecha de corte: 2026-12-16 (America/Santiago)
Repositorio: `<ruta-local>\gen-ai-skills-root\gen-ai-skills`. Rama `main`, igual a `origin/main` en `121fabc`. Detalle del árbol en `docs/CONTEXT.md`.

## Estado actual

- Se ejecutó `docs/plans/PLAN_actualizacion_skills.md` (P01–P13, SG-16) y se fusionó en `main` (PR #1, commits `061e5b9` y `48471a9`).
- El repositorio ya no versiona copias de las skills (SG-13); `grill-me` se versiona como archivos propios (SG-14); hay 15 skills globales (SG-15).
- `ca98fdc` alinea los rectores e incluye academia y las nuevas skills globales.
- `672500f` aplica `docs/plans/PLAN_mejoras_auditoria_skills.md` (SG-17), que corrige la sección 4 de la auditoría `docs/auditoria/auditoria_skills_20261215.md`, y alinea `CHANGELOG.md` y `grill-me/README.md`. P13: `TOTAL OK (24 archivos)`. P06 (eliminar `agents/openai.yaml`) quedó sin autorizar.
- `121fabc` elimina `CONTRIBUTING.md`, `SECURITY.md` y `examples/` y versiona auditorías, migraciones y prompts (SG-18). Los cuatro commits llegaron a `main` con el PR #2, fusionado por rebase el 2026-12-16 (`ca98fdc`, `672500f`, `91cf0a2` y `121fabc`).
- Perfil de usuario sincronizado el 2026-12-15 (`~/.claude/skills` y `~/.agents/skills`, segunda ejecución sin diferencias).
- Decisiones en [DECISIONS.md](DECISIONS.md) (SG-01 a SG-18); evidencia en [CONTEXT.md](CONTEXT.md).

## Al retomar

1. Leer este archivo, `docs/CONTEXT.md` y `docs/DECISIONS.md`.
2. Consultar `git status -sb`, `git log --oneline -5` y `git log origin/main..HEAD`.
3. Para sincronizar y ver las rutas por agente, `skills/skill-globales/README.md`; para el orden de cierre, la sección «Flujo de cierre» de `AGENTS.md`.

## Próximas acciones

1. **Commit de esta consolidación** en `main` y push. Cierre: `docs/CONTEXT.md`, `docs/DECISIONS.md` y `docs/HANDOFF.md` sin cambios pendientes y `main` igual a `origin/main`.
2. **Reiniciar la sesión del agente** antes de usar las skills sincronizadas, y comprobar que cada agente las carga desde su ruta. Cierre: resultado observado.
3. **Pendiente anterior que sigue vigente:** probar el flujo `alinear-rectores-proyecto` y `consolidar-sesion-proyecto` en `mgtr-ti-root`. Cierre: resultado observado.

## Riesgos, bloqueos y discrepancias

- **Cambios previos sin revisión.** Los cambios de `alinear-rectores-proyecto`, `auditar-contratos-proyecto` y su matriz, `ingenieria-software` (paso 5) y el script `.ps1` se commitearon en `121fabc` a pedido del usuario, sin revisión de contenido en esta sesión.
- **`grill-me` conserva menciones de proveedor** en las insignias y en «Usage» de su `README.md`, y `references/codex.md` sigue nombrando herramientas concretas (fuera del alcance del plan de mejoras).
- **Merge por rebase y hashes nuevos.** Los PR #1 y #2 reescribieron los commits de sus ramas (`002655e`→`69949ba`, `bcc6913`→`c994421`; `22283d7`→`ca98fdc`, `b516182`→`672500f`, `87656e5`→`91cf0a2`, `65ffaaa`→`121fabc`). Ningún archivo versionado cita ya los hashes viejos (`git grep`); solo están en el reflog.
- **CRLF en disco.** Varios archivos siguen en CRLF fuera del índice (ver `docs/CONTEXT.md`) y Git los normaliza al tocarlos.
- **Rutas no verificadas por ejecución.** Las rutas por agente no se comprobaron ejecutando cada agente, y las de Gemini CLI bajo su reemplazo anunciado tampoco están verificadas.
- **Datos personales en el historial.** Los ya publicados siguen en el historial de `origin/main`; limpiarlo exigiría reescribirlo.
- **Material local que no se versiona.** `docs/archivados/` no se versiona, así que un clon nuevo no tiene el plan de IS-GLOBAL. Los prompts de `prompts/archivados/` citan rutas que solo existen en ese material local.
- **Precedencia por agente.** Con el mismo nombre de skill en varios niveles, cada agente resuelve la precedencia de forma distinta.

## Pendientes de decisión del usuario

- **Destinos del perfil.** Si el script debe sincronizar también `~/.gemini/skills`. Hoy los destinos por defecto propuestos son `~/.claude/skills` y `~/.agents/skills`, y el usuario mencionó `~/.gemini` (SG-13).
- **Agentes de un proveedor.** Si se eliminan los 9 `agents/openai.yaml` (P06 del plan de mejoras, listo para ejecutar con la frase «elimina los openai.yaml») o se conservan como adaptador opcional.
- **Versión.** Si se publica una versión, decidir la fuente de verdad entre `VERSION` (`v0.10.1`) y `CHANGELOG.md` `[Unreleased]`.
- **Validación de `evaluacion-cruzada-tesis`.** Si requiere validación oficial y un ensayo con una tesis real.
- **Reglas aplicables a `skills/skill-globales/`.** Si es un dominio sujeto a las reglas de `AGENTS.md` sobre `SKILL.md`, o un caso exento (`CONTRIBUTING.md` ya no existe).
- **Dependencia diferida.** Cuándo retomar la dependencia de `ingenieria-software` y `auditoria-software` respecto de `skills/ingenieria-software/` (SG-07).
- **`~/.codex/skills`.** Cuándo retirarlo (SG-09).
- **Histórico con rutas locales.** Si `auditoria_skill_mrti_resultado.md` se anonimiza para versionarlo o se deja fuera.
- **Historial público.** Si se reescribe el historial para retirar los datos personales ya publicados (no se recomienda por defecto).
