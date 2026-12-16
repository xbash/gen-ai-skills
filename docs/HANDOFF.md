# HANDOFF — Punto de entrada para la siguiente sesión

Fecha de corte: 2026-12-15 (America/Santiago)
Repositorio: `<ruta-local>\gen-ai-skills-root\gen-ai-skills`. `origin/main` en `48471a9`; la rama local `alinea-rectores-20261215` tiene dos commits más, `22283d7` y `b516182`, sin subir. Cambios sin commit detallados en `docs/CONTEXT.md`.

## Estado actual

- Se ejecutó `docs/plans/PLAN_actualizacion_skills.md` (P01–P13, SG-16) y se fusionó en `main` (PR #1, commits `061e5b9` y `48471a9`).
- El repositorio ya no versiona copias de las skills (SG-13); `grill-me` se versiona como archivos propios (SG-14); hay 15 skills globales (SG-15).
- `22283d7` alinea los rectores e incluye academia y las nuevas skills globales.
- `b516182` aplica `docs/plans/PLAN_mejoras_auditoria_skills.md` (SG-17), que corrige la sección 4 de la auditoría `docs/auditoria/auditoria_skills_20261215.md`, y alinea `CHANGELOG.md` y `grill-me/README.md`. P13: `TOTAL OK (24 archivos)`. P06 (eliminar `agents/openai.yaml`) quedó sin autorizar.
- Perfil de usuario sincronizado el 2026-12-15 (`~/.claude/skills` y `~/.agents/skills`, segunda ejecución sin diferencias).
- Decisiones en [DECISIONS.md](DECISIONS.md) (SG-01 a SG-17); evidencia en [CONTEXT.md](CONTEXT.md).

## Al retomar

1. Leer este archivo, `docs/CONTEXT.md` y `docs/DECISIONS.md`.
2. Consultar `git status -sb`, `git log --oneline -5` y `git log origin/main..HEAD`.
3. Para sincronizar y ver las rutas por agente, `skills/skill-globales/README.md`; para el orden de cierre, la sección «Flujo de cierre» de `AGENTS.md`.

## Próximas acciones

1. **Commit de esta consolidación**, aparte, en la rama `alinea-rectores-20261215`. Cierre: `docs/CONTEXT.md`, `docs/DECISIONS.md` y `docs/HANDOFF.md` sin cambios pendientes.
2. **Resolver los archivos borrados en disco** (`CONTRIBUTING.md`, `SECURITY.md`, `examples/`): restaurarlos con `git restore` o confirmar su eliminación. Va antes de publicar, porque `README.md` y `AGENTS.md` los citan. Cierre: `git status` sin esos borrados, o un commit que los elimine y corrija sus referencias.
3. **`precheck-publica-repo` y publicación.** Ejecutar el precheck sobre la rama (repositorio público), hacer push y abrir un pull request, o fusionar en `main` según indique el usuario. Cierre: `main` y `origin/main` en el mismo commit y un precheck sin hallazgos críticos.
4. **Reiniciar la sesión del agente** antes de usar las skills sincronizadas, y comprobar que cada agente las carga desde su ruta. Cierre: resultado observado.
5. **Pendiente anterior que sigue vigente:** probar el flujo `alinear-rectores-proyecto` y `consolidar-sesion-proyecto` en `mgtr-ti-root`. Cierre: resultado observado.

## Riesgos, bloqueos y discrepancias

- **Cambios de origen no verificado.** Los 5 archivos de skills modificados sin commit (`alinear-rectores-proyecto`, `auditar-contratos-proyecto` y su matriz, `ingenieria-software` y el script `.ps1`) tienen un origen anterior a esta sesión, sin verificar. La sincronización del 2026-12-15 ya instaló esa versión en el perfil.
- **Archivos borrados sin causa conocida.** `CONTRIBUTING.md`, `SECURITY.md` y `examples/` faltan en disco; publicar la rama sin resolverlo deja referencias rotas si se llegaran a commitear los borrados.
- **`grill-me` conserva menciones de proveedor** en las insignias y en «Usage» de su `README.md`, y `references/codex.md` sigue nombrando herramientas concretas (fuera del alcance del plan de mejoras).
- **Auditoría sin seguimiento.** El plan y `CHANGELOG.md` citan `docs/auditoria/auditoria_skills_20261215.md`, que no está versionado; un clon nuevo no lo tiene.
- **Merge por rebase y hashes nuevos.** El PR #1 reescribió los dos commits locales previos (`002655e` y `bcc6913` pasaron a `69949ba` y `c994421`). `main` local se alineó con `origin/main`; los hashes viejos solo están en el reflog.
- **CRLF en disco.** Varios archivos siguen en CRLF fuera del índice (ver `docs/CONTEXT.md`) y Git los normaliza al tocarlos.
- **Rutas no verificadas por ejecución.** Las rutas por agente no se comprobaron ejecutando cada agente, y las de Gemini CLI bajo su reemplazo anunciado tampoco están verificadas.
- **Datos personales en el historial.** Los ya publicados siguen en el historial de `origin/main`; limpiarlo exigiría reescribirlo.
- **Material local que no se versiona.** `docs/archivados/` no se versiona, así que un clon nuevo no tiene el plan de IS-GLOBAL. Los prompts de `prompts/archivados/` citan rutas que solo existen en ese material local.
- **Precedencia por agente.** Con el mismo nombre de skill en varios niveles, cada agente resuelve la precedencia de forma distinta.

## Pendientes de decisión del usuario

- **Publicación de la rama.** Cómo publicar `alinea-rectores-20261215`: pull request o fusión directa.
- **Cambios previos sin commitear.** Qué hacer con los cambios en 4 skills y el script `.ps1`: revisarlos, commitearlos o descartarlos.
- **Destinos del perfil.** Si el script debe sincronizar también `~/.gemini/skills`. Hoy los destinos por defecto propuestos son `~/.claude/skills` y `~/.agents/skills`, y el usuario mencionó `~/.gemini` (SG-13).
- **Archivos borrados en disco.** Si `CONTRIBUTING.md`, `SECURITY.md` y `examples/` se restauran o se eliminan.
- **Archivos sin seguimiento.** Si se versionan `docs/auditoria/`, `docs/migraciones/`, `prompts/auditoria/` y `prompts/dominios/`.
- **Agentes de un proveedor.** Si se eliminan los 9 `agents/openai.yaml` (P06 del plan de mejoras, listo para ejecutar con la frase «elimina los openai.yaml») o se conservan como adaptador opcional.
- **Versión.** Si se publica una versión, decidir la fuente de verdad entre `VERSION` (`v0.10.1`, sin seguimiento en Git) y `CHANGELOG.md` `[Unreleased]`, y si `VERSION` se versiona.
- **Validación de `evaluacion-cruzada-tesis`.** Si requiere validación oficial y un ensayo con una tesis real.
- **Reglas aplicables a `skills/skill-globales/`.** Si es un dominio sujeto a las reglas de `CONTRIBUTING.md` y `AGENTS.md` sobre `SKILL.md`, o un caso exento.
- **Dependencia diferida.** Cuándo retomar la dependencia de `ingenieria-software` y `auditoria-software` respecto de `skills/ingenieria-software/` (SG-07).
- **`~/.codex/skills`.** Cuándo retirarlo (SG-09).
- **Historial público.** Si se reescribe el historial para retirar los datos personales ya publicados (no se recomienda por defecto).
