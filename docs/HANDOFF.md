# HANDOFF — Punto de entrada para la siguiente sesión

Fecha de corte: 2026-12-24 (America/Santiago)
Repositorio: `<ruta-local>\gen-ai-skills-root\gen-ai-skills`. Rama `main`; último commit verificado `e28f0d2` (dominio `oracle-dba-admin`); esta consolidación va en el commit siguiente. Detalle del árbol en `docs/CONTEXT.md`.

## Estado actual

- Dominio nuevo `skills/oracle-dba-admin/` (SG-28, commit `e28f0d2`): router, base, checklist y ocho módulos para Oracle 19c. Solo validación estática y revisión por agente; ningún comando ejecutado contra una base (detalle en `docs/CONTEXT.md`).
- Dominio nuevo `skills/arquitectura-soluciones/` (SG-20).
- `prompts/` reorganizado en `ajusta-skills/`, `audita-dominios/`, `audita-skills/` y `audita-skills2/` (SG-21); se eliminaron los prompts antiguos.
- Cinco skills globales retiradas; quedan 10 (SG-22). `consolidar-sesion-proyecto` vuelve a no tener `model:` (coincide con `HEAD`).
- `setup-skills/` y `.claude/settings.json` ignorados (SG-23, SG-25).
- Cuatro roles en `AGENTS.md` y en el workflow v1.1 (SG-24); subagentes `planificador`, `ejecutor` y `revisor` en `~/.claude/agents/`, probados en Claude Code con una tarea corta cada uno: respetaron su rol (detalle en `docs/CONTEXT.md`); el modelo efectivo de cada uno no se comprobó.
- Perfil sincronizado el 2026-12-19 en los tres destinos tras `ab96980`; segunda ejecución sin diferencias (30 copias). Reiniciar la sesión del agente para usar las copias nuevas.
- Flujo de cierre probado en `mgtr-ti-tesis-v43` (2026-12-19): consolidación, commit `1f13ee9`, `precheck-publica-repo` sin hallazgos críticos ni altos y push, cada paso autorizado. La prueba mostró que la consolidación anterior de ese proyecto afirmaba «2 commits sin subir», falso tras el push; de ahí la regla SG-27 en `consolidar-sesion-proyecto` (`ab96980`).
- Rectores alineados (ALR-01 a ALR-11): `git grep` sin rutas antiguas de `prompts/` ni la sección «Selección eficiente», `git diff --check` limpio y LF en los archivos tocados. Solo validación estática.
- Publicado: `precheck-publica-repo` sin hallazgos bloqueantes; PR #3 fusionado con merge commit `b4c9b2f` (conserva `c2a69ce` y `13ed1a3`); rama borrada.
- Roles homologados en Codex CLI y Antigravity (SG-26): reglas globales, subagentes por rol y modelo por defecto de la sesión principal (Astra High, Carbon High).
- Decisiones en [DECISIONS.md](DECISIONS.md) (SG-01 a SG-28); evidencia en [CONTEXT.md](CONTEXT.md).

## Al retomar

1. Leer este archivo, `docs/CONTEXT.md` y `docs/DECISIONS.md`.
2. Consultar `git status -sb`, `git log --oneline -5` y `git log origin/main..HEAD`.
3. Para sincronizar y ver las rutas por agente, `skills/skill-globales/README.md`; para el orden de cierre y los roles, las secciones «Flujo de cierre» y «Roles de trabajo y selección de modelos» de `AGENTS.md`.

## Próximas acciones

1. **Publicar SG-28** según el «Flujo de cierre» de `AGENTS.md` (cada paso requiere autorización): commit de esta consolidación, `precheck-publica-repo` y push. Antes del push, resolver el pendiente de decisión sobre derechos. Cierre: `main` igual a `origin/main` y árbol limpio.
2. **Probar los procedimientos de `oracle-dba-admin` en un ambiente no productivo** (usuario). Cierre: los módulos usados en producción tienen sus comandos ejecutados.
3. **Verificar R1 y R2** con el revisor. Cierre: puerta `APROBADO`.
4. **Probar los subagentes en Codex CLI y Antigravity** (usuario): una tarea corta por rol. Cierre: cada subagente respeta su rol y se observa qué modelo usó.
5. **Observar SG-27** en la próxima consolidación de otro proyecto con envío pendiente. Cierre: el traspaso no afirma un estado del remoto que el envío deje obsoleto.

## Riesgos, bloqueos y discrepancias

- **Oracle sin prueba funcional.** Algunos detalles de `oracle-dba-admin` no salen de los libros descargados (por ejemplo, `gv$session.blocking_session`) sino del conocimiento del modelo.
- **Cambios previos sin revisión.** Los cambios de `alinear-rectores-proyecto`, `auditar-contratos-proyecto` y su matriz, `ingenieria-software` (paso 5) y el script `.ps1` se commitearon en `121fabc` a pedido del usuario, sin revisión de contenido en esta sesión.
- **Merge por rebase y hashes nuevos.** Los PR #1 y #2 reescribieron los commits de sus ramas (`002655e`→`69949ba`, `bcc6913`→`c994421`; `22283d7`→`ca98fdc`, `b516182`→`672500f`, `87656e5`→`91cf0a2`, `65ffaaa`→`121fabc`). Ningún archivo versionado cita ya los hashes viejos (`git grep`); solo están en el reflog.
- **CRLF en disco.** `LICENSE` y `VERSION` siguen en CRLF fuera del índice; Git los normaliza al tocarlos. Para verificar saltos de línea, usar `git ls-files --eol`: en este Bash, `grep -c $'\r'` dentro de `$(...)` da conteos falsos.
- **Rutas no verificadas por ejecución.** Las rutas por agente no se comprobaron ejecutando cada agente, y las de Gemini CLI bajo su reemplazo anunciado tampoco están verificadas.
- **Datos personales en el historial.** Los ya publicados siguen en el historial de `origin/main`; limpiarlo exigiría reescribirlo.
- **Material local que no se versiona.** `docs/archivados/` no se versiona, así que un clon nuevo no tiene el plan de IS-GLOBAL.
- **Prompts sin revisar.** El contenido de los prompts movidos a `prompts/audita-dominios/` y `prompts/audita-skills2/` no se revisó; solo se corrigieron las rutas a `00_iniciar_workflow_dominio.md`. `workflows/workflow_skills_dominio_v1.md` (reemplazado por v1.1) cita prompts que ya no existen en la raíz.
- **Tres destinos en el perfil.** `~/.gemini/skills` no está entre los destinos por defecto del script: tras cada cambio hay que ejecutar además `-Destinos "$HOME\.gemini\skills" -Force`, o la copia de Gemini quedará desfasada respecto de `~/.agents/skills`.
- **Reglas de roles duplicadas.** La tabla de roles está copiada en `AGENTS.md`, `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` y `~/.gemini/GEMINI.md`, sin sincronización automática: un cambio exige editar las cuatro.
- **Roles sin control real de permisos.** En Codex el sandbox de los subagentes se hereda de la sesión principal, y en Antigravity no se verificaron los nombres de herramientas: «solo lectura» del planificador y el revisor depende de sus instrucciones. Tampoco se verificó qué modelo concreto usa Antigravity para `pro` y `flash`.
- **Nombres de modelos volátiles.** Los modelos de SG-26 cambian cada pocos meses (en diciembre de 2026 se retiraron GPT-5.6 y Gemini 4 Argon); revisar la homologación con cada generación.
- **Precedencia por agente.** Con el mismo nombre de skill en varios niveles, cada agente resuelve la precedencia de forma distinta.

## Pendientes de decisión del usuario

- **Publicar `oracle-dba-admin`.** El texto es de redacción propia y los libros quedan fuera; no hubo muestreo completo de copia ni se verificó que la licencia de Oracle permita publicar un derivado.
- **Versión.** Si se publica una versión, decidir la fuente de verdad entre `VERSION` (`v0.10.1`) y `CHANGELOG.md` `[Unreleased]`.
- **Validación de `evaluacion-cruzada-tesis`.** Si requiere validación oficial y un ensayo con una tesis real.
- **Reglas aplicables a `skills/skill-globales/`.** Si es un dominio sujeto a las reglas de `AGENTS.md` sobre `SKILL.md`, o un caso exento (`CONTRIBUTING.md` ya no existe).
- **Dependencia diferida.** Cuándo retomar la dependencia de `ingenieria-software` y `auditoria-software` respecto de `skills/ingenieria-software/` (SG-07).
- **`~/.codex/skills`.** Cuándo retirarlo (SG-09).
- **Copias retiradas en el perfil.** Si se borran de `~/.claude/skills` y `~/.agents/skills` las copias de las cinco skills globales retiradas (algunas, como `ponytail`, también llegan por plugins). El script no las borra.
- **Historial público.** Si se reescribe el historial para retirar los datos personales ya publicados (no se recomienda por defecto).
