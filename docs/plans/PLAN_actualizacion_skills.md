# PLAN_actualizacion_skills

- **Fecha:** 2026-12-15
- **Origen:** auditoría de skills (31 skills evaluados) y su plan de mejora.
- **Ejecutor previsto:** Haiku 5.5. Solo ejecuta; no decide ni redacta.
- **Estado global:** READY_FOR_EXECUTION, condicionado a la autorización G0 (AGENTS.md exige autorización explícita para movimientos y eliminaciones).
- **Raíz (R):** `/c/rutinas-local/gen-ai-skills-root/gen-ai-skills`
- **Respaldo (D):** `/c/rutinas-local/gen-ai-skills-root/respaldo/skills-actualizacion_20261215`

## Instrucciones para el ejecutor

1. Antes de empezar exige G0: el usuario debe haber escrito «autorizo ejecutar PLAN_actualizacion_skills». Sin esa frase, no ejecutes nada.
2. Ejecuta P01 → P13 en orden. Cada paso usa solo Bash. Copia scripts y textos tal cual; no los reescribas.
3. No explores, no releas archivos editados, no leas más de lo que pide el paso.
4. Tras cada paso corre su verificación una sola vez y compárala con «Esperado».
5. DETENTE y reporta (paso, comando, salida) si: un `assert` falla, `old_text` no existe o aparece ≠ 1 vez, una ruta no existe, o la verificación no coincide con lo esperado.
6. No reintentes ni improvises alternativas. No hagas staging, commit ni push. No toques archivos que el plan no nombra.
7. Al terminar responde solo: pasos OK, pasos fallidos y la salida de P13.

## Decisiones de diseño fijadas

| ID | Decisión |
|---|---|
| D1 | Fuente única de las skills: `skills/skill-globales/` (así lo declaran `AGENTS.md` y `skills/skill-globales/README.md`). Las copias `.agents/`, `.claude/` y `.gemini/` se regeneran al final (P12) con `sincronizar_skills_en_proyecto.ps1 -Proyecto <R> -Force`. No se editan a mano. Su divergencia actual es desactualización, no una fuente alternativa. |
| D2 | `auditar-contratos-proyecto`: se conserva la de `skill-globales`. Se elimina `skills/ingenieria-software/auditar-contratos-proyecto/` y el README del dominio apunta a la ruta global. |
| D3 | Se conservan sin cambios `examples/playwright/` (referenciado en `examples/README.md:8` como paquete de referencia) y `skills/precheck-publica-repo/` (carpeta de reglas del dominio sin `SKILL.md`, citada en `docs/CONTEXT.md:14`). No son duplicados a eliminar. |
| D4 | Lo que se mueve para acortar un `SKILL.md` va a `references/`, porque son procedimientos y no plantillas. Única excepción: `consolidar-sesion-proyecto/assets/contenido-artefactos.md`. |
| D5 | Texto agnóstico para la fuente de instrucciones: «archivo de instrucciones del proyecto (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`)». |
| D6 | `grill-me`: el bloque «Codex adaptations» va a `references/codex.md`. En el cuerpo, `AskUserQuestion` pasa a «the client's interactive question tool». |
| D7 | `playwright`: se reemplaza `$CODEX_HOME` por la variable `SKILL_DIR`. |
| D8 | Corregida en la ejecución: `grill-me/SKILL.md`, `playwright/SKILL.md` y `playwright/references/cli.md` estaban en CRLF y se convirtieron a LF (`sed -i 's/\r$//'`) antes de P05 y P06, con autorización del usuario. |
| D9 | Ruta del plan: la pidió el usuario (`docs/plans/`). `DECISIONS.md:37` solo propone `<topic>-plan.md` y no está aprobada. |
| D10 | Hay cambios sin commit ajenos a este plan. Se protegen con el respaldo de P01 y sin operaciones Git. |

## Fuera de alcance

- Tabla de `skills/skill-globales/README.md` (no lista las 7 skills nuevas) y alineación de `README.md` / `CHANGELOG.md`.
- `agents/openai.yaml` dentro de skills; `model: sonnet` en el frontmatter de `consolidar-sesion-proyecto`.
- `skills/skill-globales/grill-me/README.md:21` (cita `request_user_input`).
- `skills/geoespacial/cr2.md`; secciones «Conocimiento incluido» de geoespacial.
- Cualquier commit, push o cambio de versión.

## Trazabilidad

| Hallazgo | Pasos |
|---|---|
| 1. Frontmatter geoespacial y recorte de «Conceptos clave» | P03 |
| 2. Fuente única, copias y duplicados | P01, P02, P12 |
| 3a. grill-me | P05 |
| 3b. playwright | P06 |
| 3c. Referencias a `AGENTS.md` | P04 |
| 4. reverse-engineer-anything | P07 |
| 5. planificar-cambios y consolidar-sesion-proyecto | P08, P09 |
| 6. Formato de salida en emprendimiento | P10 |
| 7. find-skills | P11 |
| Verificación global | P13 |

Orden: P02 (duplicados) va antes que el punto 3 (P04–P06). La regeneración de copias (P12) va después de todas las ediciones; regenerarlas antes obligaría a sincronizar dos veces.

Los scripts de P03, P07, P08, P09 y P10 se probaron sobre una copia de los archivos originales y terminaron sin errores.

---

## P01 — Respaldo (P0, READY)

- **Herramienta:** Bash. **Dependencias:** G0.

```bash
set -e
R=/c/rutinas-local/gen-ai-skills-root/gen-ai-skills
D=/c/rutinas-local/gen-ai-skills-root/respaldo/skills-actualizacion_20261215
[ ! -e "$D" ] || { echo "STOP: el respaldo ya existe"; exit 1; }
mkdir -p "$D/skills/ingenieria-software"
cp -r "$R/skills/skill-globales" "$R/skills/geoespacial" "$R/skills/emprendimiento" "$D/skills/"
cp -r "$R/skills/ingenieria-software/auditar-contratos-proyecto" "$R/skills/ingenieria-software/README.md" "$D/skills/ingenieria-software/"
cp -r "$R/.agents" "$R/.claude" "$R/.gemini" "$D/"
for p in skills/skill-globales skills/geoespacial skills/emprendimiento skills/ingenieria-software/auditar-contratos-proyecto skills/ingenieria-software/README.md .agents .claude .gemini; do diff -r "$R/$p" "$D/$p" && echo "OK $p"; done
```

- **Esperado:** 8 líneas `OK ...` y ninguna salida de `diff`.
- **Aceptación:** el respaldo existe y es idéntico al origen.

## P02 — Duplicado de auditar-contratos-proyecto (P1)

**P02a (READY)** — el README del dominio apunta a la ruta global.

```bash
python -I - <<'EOF'
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico')
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
p = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/ingenieria-software/README.md'
sub(p, 'Base + `auditar-contratos-proyecto/SKILL.md`; consulta su matriz', 'Base + `../skill-globales/auditar-contratos-proyecto/SKILL.md`; consulta su matriz')
sub(p, '| `auditar-contratos-proyecto/SKILL.md` | Auditoría documental', '| `../skill-globales/auditar-contratos-proyecto/SKILL.md` | Auditoría documental')
print('OK')
EOF
grep -c "../skill-globales/auditar-contratos-proyecto/SKILL.md" /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/ingenieria-software/README.md
```

- **Esperado:** `OK` y luego `2`.

**P02b (REQUIRES_CONFIRMATION: eliminación; G0 la cubre)** — elimina la copia duplicada. Precondición: P01 y P02a en OK.

```bash
R=/c/rutinas-local/gen-ai-skills-root/gen-ai-skills
D=/c/rutinas-local/gen-ai-skills-root/respaldo/skills-actualizacion_20261215
[ -d "$D/skills/ingenieria-software/auditar-contratos-proyecto" ] || { echo "STOP: sin respaldo"; exit 1; }
grep -rn "ingenieria-software/auditar-contratos-proyecto" "$R" --include=*.md --include=*.ps1 --include=*.json --exclude-dir=archivados --exclude-dir=.git --exclude-dir=.agents --exclude-dir=.claude --exclude-dir=.gemini && { echo "STOP: hay referencias"; exit 1; }
rm -r "/c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/ingenieria-software/auditar-contratos-proyecto"
[ ! -e "$R/skills/ingenieria-software/auditar-contratos-proyecto" ] && echo "ELIMINADO"
```

- **Esperado:** `ELIMINADO` (sin `STOP`).

## P03 — Frontmatter en geoespacial (P1, READY)

Antepone `name` y `description` (propósito + «Usar cuando …») a las 8 `SKILL.md`. En `catalogos-stac` mueve «Conceptos clave» a `references/conceptos-clave.md`.

```bash
python -I - <<'EOF'
import os
R = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/geoespacial'
dirs = ['analisis-espaciotemporal', 'analisis-terreno-proximidad', 'catalogos-stac', 'deep-learning-geoespacial',
        'modelamiento-geoespacial', 'preparacion-datos-geoespaciales', 'reproducibilidad-geoespacial', 'teledeteccion-optica']
for d in dirs:
    p = f'{R}/{d}/SKILL.md'
    t = open(p, encoding='utf-8', newline='').read()
    assert not t.startswith('---'), d + ' ya tiene frontmatter'
    L = t.split('\n')
    assert L[0].startswith('# ') and L[1] == '' and L[2] == '## Propósito' and L[4] == '' and L[5] == '## USAR CUANDO' and L[7] == '' and L[8] == '## NO USAR CUANDO', d
    prop = L[3].strip()
    uc = L[6].strip()
    assert '"' not in prop + uc and '\\' not in prop + uc, d
    desc = f'{prop} Usar cuando {uc[0].lower()}{uc[1:]}'
    if d == 'catalogos-stac':
        assert L[14] == '## Conceptos clave' and L[28] == '## Workflow'
        os.makedirs(f'{R}/{d}/references', exist_ok=True)
        dest = f'{R}/{d}/references/conceptos-clave.md'
        assert not os.path.exists(dest)
        open(dest, 'w', encoding='utf-8', newline='\n').write('# Conceptos clave de STAC\n\n' + '\n'.join(L[15:28]).strip('\n') + '\n')
        L = L[:14] + ['## Conceptos clave', '', 'Para el modelo STAC (Item, Collection, Catalog) y su relación con COG y GeoParquet, lee `references/conceptos-clave.md` solo si lo necesitas.', ''] + L[28:]
    open(p, 'w', encoding='utf-8', newline='\n').write(f'---\nname: {d}\ndescription: "{desc}"\n---\n\n' + '\n'.join(L))
    print('OK', d)
EOF
cd /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/geoespacial && head -qn1 */SKILL.md | grep -c '^---$'; ls catalogos-stac/references
```

- **Esperado:** 8 líneas `OK ...`, luego `8`, luego `conceptos-clave.md`.

## P04 — Referencias a AGENTS.md en skills globales (P1, READY)

```bash
python -I - <<'EOF'
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico')
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
G = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales'
sub(f'{G}/precheck-publica-repo/SKILL.md',
    '2. Revisar `AGENTS.md`, `README.md`, `LICENSE`',
    '2. Revisar el archivo de instrucciones del proyecto (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`), `README.md`, `LICENSE`')
sub(f'{G}/retomar-sesion-proyecto/SKILL.md',
    '2. Leer las instrucciones `AGENTS.md` aplicables, globales y locales, siguiendo su alcance y precedencia. Si existen archivos de instrucciones propios de cada herramienta, leerlos también y señalar si contradicen a `AGENTS.md`; no asumir cuál prevalece.',
    '2. Leer las instrucciones aplicables, globales y locales, del archivo de instrucciones del proyecto (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`), siguiendo su alcance y precedencia. Si coexisten varios de estos archivos, leerlos todos y señalar si se contradicen; no asumir cuál prevalece.')
sub(f'{G}/retomar-sesion-proyecto/SKILL.md',
    '- Respetar las instrucciones de seguridad y el alcance de `AGENTS.md`.',
    '- Respetar las instrucciones de seguridad y el alcance del archivo de instrucciones del proyecto.')
sub(f'{G}/planificar-cambios/SKILL.md',
    '1. Leer AGENTS.md global y las instrucciones aplicables del repositorio y componente. Si existen archivos de instrucciones propios de cada herramienta, leerlos también y señalar si contradicen a `AGENTS.md`.',
    '1. Leer las instrucciones globales y las aplicables del repositorio y componente, contenidas en el archivo de instrucciones del proyecto (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`). Si coexisten varios, leerlos todos y señalar si se contradicen.')
print('OK')
EOF
cd /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales && grep -n "AGENTS.md" precheck-publica-repo/SKILL.md retomar-sesion-proyecto/SKILL.md planificar-cambios/SKILL.md | grep -vc "CLAUDE.md"
```

- **Esperado:** `OK` y luego `0`.

## P05 — grill-me (P1, READY)

```bash
python -I - <<'EOF'
import os
R = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/grill-me'
p = f'{R}/SKILL.md'
L = open(p, encoding='utf-8', newline='').read().split('\n')
assert L[10] == '## Codex adaptations' and L[33] == '  question round, or a pause.' and L[35] == '## Procedure'
os.makedirs(f'{R}/references', exist_ok=True)
dest = f'{R}/references/codex.md'
assert not os.path.exists(dest)
open(dest, 'w', encoding='utf-8', newline='\n').write('# Codex adaptations\n\n' + '\n'.join(L[12:34]).strip('\n') + '\n')
new = L[:10] + ['## Client adaptations', '', "If the client's question tool or its limits differ from those named in this skill, read `references/codex.md` first.", ''] + L[35:]
t = '\n'.join(new)
for o, n in [('the questions are asked with **AskUserQuestion**', "the questions are asked with **the client's interactive question tool**"),
             ('Each round is one **AskUserQuestion** call.', 'Each round is one **interactive question call**.')]:
    assert t.count(o) == 1, o
    t = t.replace(o, n)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('OK')
EOF
cd /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/grill-me && grep -cE "request_user_input|AskUserQuestion|Codex|CODEX" SKILL.md; wc -l < references/codex.md
```

- **Esperado:** `OK`, luego `0`, luego un número entre `20` y `30`.

## P06 — playwright (P1, READY)

```bash
python -I - <<'EOF'
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico')
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
G = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/playwright'
sub(f'{G}/SKILL.md',
    'export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"\nexport PWCLI="$CODEX_HOME/skills/playwright/scripts/playwright_cli.sh"\n```\n\nUser-scoped skills install under `$CODEX_HOME/skills` (default: `~/.codex/skills`).',
    'export SKILL_DIR="/path/to/this/skill"   # folder that contains this SKILL.md\nexport PWCLI="$SKILL_DIR/scripts/playwright_cli.sh"\n```')
sub(f'{G}/references/cli.md',
    'export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"\nexport PWCLI="$CODEX_HOME/skills/playwright/scripts/playwright_cli.sh"\n"$PWCLI" --help\n```\n\nUser-scoped skills install under `$CODEX_HOME/skills` (default: `~/.codex/skills`).',
    'export SKILL_DIR="/path/to/this/skill"   # folder that contains the skill\'s SKILL.md\nexport PWCLI="$SKILL_DIR/scripts/playwright_cli.sh"\n"$PWCLI" --help\n```')
print('OK')
EOF
cd /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/playwright && grep -ciE "CODEX_HOME|\.codex" SKILL.md references/cli.md
```

- **Esperado:** `OK`, luego `SKILL.md:0` y `references/cli.md:0`.

## P07 — reverse-engineer-anything (P1, READY)

Mueve 4 secciones a `references/`, deja un enrutador y quita `version` y `tool_count` del frontmatter.

```bash
python -I - <<'EOF'
import os
R = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/reverse-engineer-anything'
p = f'{R}/SKILL.md'
L = open(p, encoding='utf-8', newline='').read().split('\n')
assert L[0] == '---' and L[3] == 'metadata:' and L[4] == '  version: "49"' and L[5] == '  tool_count: 229' and L[6] == '---' and L[8] == '# REA'
assert L[16] == '## Connect only when needed' and L[93] == '## Route the target first' and L[391] == '## Work summary-first'
assert L[448] == '## Plan broader investigations' and L[483] == '## Read only the relevant guide' and L[500] == '## Finish the task'
parts = [('connect-only-when-needed', 16, 93), ('route-the-target', 93, 391), ('work-summary-first', 391, 448), ('plan-broader-investigations', 448, 483)]
for n, a, b in parts:
    dest = f'{R}/references/{n}.md'
    assert not os.path.exists(dest), dest
    body = '\n'.join(L[a:b]).strip('\n').replace('references/', '').replace('## ', '# ', 1)
    open(dest, 'w', encoding='utf-8', newline='\n').write(body + '\n')
router = """## Route by need

Read the matching file in full before acting. Paths are relative to this skill.

| Need | Read |
|---|---|
| Before the first REA tool call, when REA tools may not be available, or after a tool failure | [references/connect-only-when-needed.md](references/connect-only-when-needed.md) |
| Choose the first tool for a given target type | [references/route-the-target.md](references/route-the-target.md) |
| Keep results small and page evidence | [references/work-summary-first.md](references/work-summary-first.md) |
| A request that spans several features or subsystems | [references/plan-broader-investigations.md](references/plan-broader-investigations.md) |
""".split('\n')
new = L[0:3] + ['---'] + L[7:16] + router + L[483:]
open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(new))
print('OK', len(new), 'lineas')
EOF
cd /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/reverse-engineer-anything && grep -ciE "version:|tool_count|codex" SKILL.md; ls references | wc -l
```

- **Esperado:** `OK 48 lineas`, luego `0`, luego `11`.

## P08 — planificar-cambios a menos de 80 líneas (P1, READY)

Dependencia: P04. Mueve procedimiento, persistencia y estado/ejecutor a `references/` y deja punteros.

```bash
python -I - <<'EOF'
import os
R = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/planificar-cambios'
p = f'{R}/SKILL.md'
L = open(p, encoding='utf-8', newline='').read().split('\n')
assert L[50] == '## Procedimiento' and L[52] == '### 1. Diagnóstico' and L[147] == '## Persistencia' and L[187] == '## Estado global' and L[197] == '## Modelo ejecutor' and L[205] == '## Respuesta final'
os.makedirs(f'{R}/references', exist_ok=True)
def w(name, text):
    dest = f'{R}/references/{name}'
    assert not os.path.exists(dest), dest
    open(dest, 'w', encoding='utf-8', newline='\n').write(text.strip('\n') + '\n')
w('procedimiento.md', '# Procedimiento de planificación\n\n' + '\n'.join(L[52:146]))
w('persistencia.md', '# Persistencia del plan y del registro\n\n' + '\n'.join(L[148:187]))
w('estado-y-ejecutor.md', '# Estado global y modelo ejecutor\n\n' + '\n'.join(L[187:204]))
new = (L[0:52]
       + ['Lee `references/procedimiento.md` y aplica sus 8 pasos en orden: diagnóstico, alcance, diseño, priorización, descomposición, secuenciación, trazabilidad y verificación del plan.', '',
          '## Persistencia', '', 'Lee `references/persistencia.md` antes de guardar el plan o el registro: define el plan canónico, el registro JSONL y qué hacer si no se puede escribir.', '',
          '## Estado global y modelo ejecutor', '', 'Lee `references/estado-y-ejecutor.md` para los estados globales y las reglas del modelo ejecutor.', '']
       + L[205:])
assert len(new) < 80, len(new)
open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(new))
print('OK', len(new), 'lineas')
EOF
wc -l < /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/planificar-cambios/SKILL.md
```

- **Esperado:** `OK 74 lineas` y `73`.

## P09 — consolidar-sesion-proyecto a menos de 80 líneas (P1, READY)

Mueve «Principios» y «Reglas de edición» a `references/`, y «Contenido de cada artefacto» a `assets/`.

```bash
python -I - <<'EOF'
import os
R = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/consolidar-sesion-proyecto'
p = f'{R}/SKILL.md'
L = open(p, encoding='utf-8', newline='').read().split('\n')
assert L[24] == '## Principios' and L[35] == '## Artefactos obligatorios' and L[48] == '## Contenido de cada artefacto' and L[75] == '## Procedimiento'
assert L[83] == '## Reglas de edición' and L[94] == '## Restricciones' and L[104] == '## Salida' and L[113] == '## Criterio de finalización'
for d in ('references', 'assets'):
    os.makedirs(f'{R}/{d}', exist_ok=True)
def w(rel, text):
    dest = f'{R}/{rel}'
    assert not os.path.exists(dest), dest
    open(dest, 'w', encoding='utf-8', newline='\n').write(text.strip('\n') + '\n')
w('references/principios-y-reglas.md', '# Principios y reglas de edición\n\n' + '\n'.join(L[24:34]) + '\n\n' + '\n'.join(L[83:93]))
w('assets/contenido-artefactos.md', '# Contenido de cada artefacto\n\n' + '\n'.join(L[49:75]))
new = (L[0:24]
       + ['## Principios y reglas de edición', '', 'Antes de editar los tres artefactos, lee `references/principios-y-reglas.md`.', '']
       + L[35:48]
       + ['## Contenido de cada artefacto', '', 'Para saber qué debe contener cada artefacto, lee `assets/contenido-artefactos.md`.', '']
       + L[75:83]
       + L[94:])
assert len(new) < 80, len(new)
open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(new))
print('OK', len(new), 'lineas')
EOF
wc -l < /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/consolidar-sesion-proyecto/SKILL.md
```

- **Esperado:** `OK 76 lineas` y `75`.

## P10 — Formato de salida en emprendimiento (P1, READY)

Añade `## Formato de salida` (4 a 8 ítems) al final de las 6 `SKILL.md` de `emprendimiento/`.

```bash
python -I - <<'EOF'
R = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/emprendimiento'
F = {
 'SKILL.md': """## Formato de salida

1. Qué se sabe (hechos) y qué se supone.
2. Qué falta.
3. Decisión condicionada.
4. Siguiente paso y skill especializada recomendada.
""",
 'definir-mvp-negocio/SKILL.md': """## Formato de salida

1. Hipótesis central y evidencia disponible.
2. MVP: flujo de negocio, entregable mínimo y exclusiones.
3. Canal de captación, entrega y cobro.
4. Recursos, dependencias y riesgos (cifras solo con fuente o supuesto explícito).
5. Criterios de aceptación y experimento previo.
6. Decisión: continuar, validar, modificar o detener, con su motivo.
""",
 'descubrir-oportunidad-negocio/SKILL.md': """## Formato de salida

1. Origen y fuentes.
2. Hechos verificados e hipótesis, por separado.
3. Problema, cliente (usuario y pagador) y segmento inicial.
4. Solución, alternativas actuales y propuesta de valor.
5. Alcance, exclusiones, recursos y restricciones.
6. Prioridades de investigación.
7. Clasificación provisional: corto plazo, mediano plazo, ambos o indeterminado.
8. Evaluación o investigación siguiente recomendada.
""",
 'validar-oportunidad-comercial/SKILL.md': """## Formato de salida

1. Decisión que se quiere tomar.
2. Tabla de hipótesis: hipótesis, método, indicador, umbral (definido antes de observar) y límite de gasto.
3. Datos observados y fuentes, o «sin datos» si no los hay.
4. Sesgos e incertidumbre.
5. Decisión: continuar, modificar o detener, con su criterio.
6. Siguientes pasos.
""",
 'evaluar-monetizacion-corto-plazo/SKILL.md': """## Formato de salida

1. Recomendación: GO, CONDITIONAL GO, PIVOT o NO-GO.
2. Evidencia que la respalda, con fuente o fecha.
3. Escenarios conservador, base y optimista (solo con datos suficientes; si no, «N/D»).
4. Matriz opcional con puntaje o «N/D» por criterio.
5. Limitaciones, riesgos e hipótesis críticas.
6. Validación comercial y calendario según recursos reales.
""",
 'evaluar-negocio-mediano-plazo/SKILL.md': """## Formato de salida

1. Clasificación: GO, CONDITIONAL GO, PIVOT o NO-GO.
2. Evaluación por criterio: evidencia y confianza, o «N/D».
3. Competidores y alternativas, con fuentes fechadas.
4. Modelo de negocio y MVP, solo en la medida respaldada por la evidencia.
5. Limitaciones y condiciones de la clasificación.
6. Experimentos recomendados y derivación (validación o MVP).
""",
}
for f, block in F.items():
    p = f'{R}/{f}'
    t = open(p, encoding='utf-8', newline='').read()
    assert '## Formato de salida' not in t, f
    open(p, 'w', encoding='utf-8', newline='\n').write(t.rstrip('\n') + '\n\n' + block)
    print('OK', f)
EOF
cd /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/emprendimiento && grep -c "^## Formato de salida" SKILL.md */SKILL.md
```

- **Esperado:** 6 líneas `OK ...` y 6 conteos con `:1`.

## P11 — find-skills: solo flujo y caso sin resultados (P1, READY)

Sobrescribe el `SKILL.md` (respaldado en P01).

```bash
F=/c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/find-skills/SKILL.md
head -2 "$F" | tail -1 | grep -q "^name: find-skills$" || { echo "STOP: archivo inesperado"; exit 1; }
cat > "$F" <<'EOF'
---
name: find-skills
description: Helps users discover and install agent skills when they ask "how do I do X", "find a skill for X", "is there a skill that can...", or want to extend agent capabilities.
---

# Find Skills

## When to use

The user asks for a skill, tool or workflow for a specialized task, or wants to extend the agent's capabilities.

## Flow

1. Identify the domain and the specific task. Build one or two short search keywords (for example `react performance`, `pr review`).
2. Run `npx skills find <keywords>`. Add `--owner <owner>` to limit the search to a GitHub owner.
3. Verify each candidate before recommending it. Check install count (prefer 1K+, be wary under 100), source reputation (official or well-known authors) and repository stars (be wary under 100). Do not recommend from search results alone.
4. Present up to three options. For each give: name and what it does, install count and source, install command, and the link `https://skills.sh/<owner>/<repo>/<skill>`.
5. Install only if the user agrees: `npx skills add <owner/repo@skill> -g -y` (`-g` installs at user level, `-y` skips prompts).

## If no skills are found

1. Say that no existing skill matched.
2. Offer to do the task directly with your own capabilities.
3. Mention that the user can create their own with `npx skills init <name>`.
EOF
wc -l < "$F"; grep -c "name: find-skills" "$F"
```

- **Esperado:** un número entre `22` y `26`, luego `1`.

## P12 — Regenerar copias .agents / .claude / .gemini (P1, READY)

Dependencia: P02–P11 en OK. Orden: simulación, ejecución real, comprobación de idempotencia.

```bash
S='C:\rutinas-local\gen-ai-skills-root\gen-ai-skills\skills\skill-globales\sincronizar_skills_en_proyecto.ps1'
P='C:\rutinas-local\gen-ai-skills-root\gen-ai-skills'
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$S" -Proyecto "$P" -WhatIf -Force 2>&1 | tail -5
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$S" -Proyecto "$P" -Force 2>&1 | tail -5
OUT=$(powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$S" -Proyecto "$P" 2>&1)
echo "igual=$(echo "$OUT" | grep -c '^igual') difiere=$(echo "$OUT" | grep -c 'difiere')"
```

- **Esperado:** la última línea es `igual=45 difiere=0` (15 skills × 3 destinos). Si la simulación falla o hay `difiere`, DETENTE.
- **Observación:** `-Force` deja respaldos en `.skill-sync/` dentro de cada destino (no están en `.gitignore`). No los borres.

## P13 — Verificación global (P0, READY)

```bash
cd /c/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills
echo "[1] sin frontmatter:"; for f in geoespacial/*/SKILL.md emprendimiento/SKILL.md emprendimiento/*/SKILL.md skill-globales/*/SKILL.md; do [ "$(head -c3 "$f")" = "---" ] || echo "$f"; done
echo "[2] proveedor en SKILL.md:"; grep -lE "request_user_input|CODEX_HOME|AskUserQuestion" skill-globales/*/SKILL.md; grep -liE "codex" skill-globales/grill-me/SKILL.md skill-globales/playwright/SKILL.md skill-globales/reverse-engineer-anything/SKILL.md
echo "[3] limites:"; wc -l skill-globales/planificar-cambios/SKILL.md skill-globales/consolidar-sesion-proyecto/SKILL.md skill-globales/reverse-engineer-anything/SKILL.md skill-globales/find-skills/SKILL.md
echo "[4] AGENTS.md sin alternativa:"; grep -n "AGENTS.md" skill-globales/precheck-publica-repo/SKILL.md skill-globales/retomar-sesion-proyecto/SKILL.md skill-globales/planificar-cambios/SKILL.md | grep -v "CLAUDE.md"
echo "[5] CR, BOM, sin newline final, enlaces rotos:"
python -I - <<'EOF'
import glob, re, os
B = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/'
fs = []
for g in ['geoespacial/**/*.md', 'emprendimiento/**/*.md']:
    fs += glob.glob(B + g, recursive=True)
for d in ['grill-me', 'playwright', 'reverse-engineer-anything', 'planificar-cambios', 'consolidar-sesion-proyecto', 'find-skills', 'precheck-publica-repo', 'retomar-sesion-proyecto']:
    fs += glob.glob(B + f'skill-globales/{d}/**/*.md', recursive=True)
for f in fs:
    b = open(f, 'rb').read()
    if b'\r' in b or b.startswith(b'\xef\xbb\xbf') or not b.endswith(b'\n'):
        print('FORMATO', f)
    if f.endswith('SKILL.md'):
        for m in re.findall(r'(?:references|assets)/[\w.-]+\.md', open(f, encoding='utf-8').read()):
            if not os.path.exists(os.path.dirname(f) + '/' + m):
                print('ENLACE ROTO', f, m)
print('fin [5]')
EOF
```

- **Esperado:**
  - `[1]`, `[2]` y `[4]`: sin líneas bajo el título.
  - `[3]`: `planificar-cambios` 73, `consolidar-sesion-proyecto` 75, `reverse-engineer-anything` 47 (menos de 150) y `find-skills` menos de 30.
  - `[5]`: solo `fin [5]`.
- **Aceptación:** todos los puntos se cumplen. Si alguno no, reporta y no corrijas.

---

## Riesgos

- **Autonomía de modelos menores:** el contenido movido a `references/` solo se aplica si el modelo lo lee. El puntero es explícito, pero conviene probar `planificar-cambios` y `consolidar-sesion-proyecto` en una sesión real.
- **Cambios sin commit ajenos al plan:** el respaldo P01 los protege; no hay operaciones Git.
- **P12 instala 7 skills nuevas en las 3 copias** (incluida `reverse-engineer-anything`, unos 138 KB por destino) y deja `.skill-sync/` sin ignorar.
- **P02b elimina** una copia de dominio; hay respaldo y comprobación de referencias.
- Este plan no mide mejora de calidad ni de tokens: AGENTS.md exige evidencia observada para afirmarlo.

## Cierre

13 pasos (P01–P13) y 10 decisiones de diseño fijadas (D1–D10). Estado: READY_FOR_EXECUTION, condicionado a G0.
