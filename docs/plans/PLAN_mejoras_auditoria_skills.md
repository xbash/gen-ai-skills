# PLAN_mejoras_auditoria_skills

- **Fecha:** 2026-12-15
- **Origen:** sección 4 de `docs/auditoria/auditoria_skills_20261215.md` («Plan de mejora priorizado»).
- **Ejecutor previsto:** modelo de rol Ejecutor (AGENTS.md, «Selección eficiente de modelos»). Solo ejecuta; no decide ni redacta.
- **Estado global:** READY_FOR_EXECUTION, condicionado a G0. P06 queda REQUIRES_CONFIRMATION y no bloquea el resto.
- **Raíz (R):** `/c/rutinas-local/gen-ai-skills-root/gen-ai-skills`
- **Respaldo (D):** `/c/rutinas-local/gen-ai-skills-root/respaldo/skills-auditoria_20261215`

## Instrucciones para el ejecutor

1. Exige G0 antes de empezar: el usuario debe haber escrito «autorizo ejecutar PLAN_mejoras_auditoria_skills». Sin esa frase, no ejecutes nada.
2. Ejecuta P01 → P13 en orden. P06 solo si el usuario escribió además «elimina los openai.yaml»; si no, sáltalo y repórtalo como omitido.
3. Cada paso usa solo Bash. Copia scripts y textos tal cual; no los reescribas, no explores, no releas archivos editados.
4. Tras cada paso compara su salida con «Esperado».
5. DETENTE y reporta (paso, comando, salida) si: un `assert` falla, aparece `STOP`, `old_text` no existe o aparece más de una vez, una ruta no existe, o la salida no coincide con «Esperado».
6. No reintentes ni improvises. No hagas staging, commit ni push. No toques archivos que el plan no nombra.
7. Al terminar responde solo: pasos OK, pasos omitidos o fallidos y la salida de P13.

## Decisiones de diseño fijadas

| ID | Decisión |
|---|---|
| D1 | Idioma: cada skill conserva su idioma actual (`grill-me`, `playwright` y `reverse-engineer-anything` en inglés; el resto en español). El texto ruso de `grill-me` se traduce al inglés. |
| D2 | `grill-me`: se reescribe `SKILL.md` completo (69 líneas). Los campos de la herramienta de preguntas concreta (límite de 4, `header`, «Other», `preview`) y la ruta del scratchpad pasan a `references/codex.md`, que se titula «Client adaptations». La licencia ya está en `grill-me/LICENSE`, que no se toca; el bloque MIT sale de `SKILL.md`. «No confirmation gate» pasa a «respetar las reglas de autorización del proyecto». Las frases de cierre en ruso de `README.md` pasan al inglés. |
| D3 | `reverse-engineer-anything`: un solo enrutador en tabla. `references/native-and-artifacts.md` se parte en el encabezado `## Native targets`: las secciones de formatos fuera de línea (de «Apple app resources» a «Offline APK signatures») van a `references/offline-artifact-formats.md`. Los anclajes que citan otros archivos (`#ghidra-startup-deadline-recovery`, NativeAOT) quedan en el archivo original. |
| D4 | Geoespacial: lo específico de Chile e incendios no se borra: pasa a `references/` de cada skill (`fuentes-ejemplo-chile.md`, `crs-ejemplo-chile.md`, `incendios.md`), y el `SKILL.md` lo enlaza. `## NO USAR CUANDO` se conserva porque no está en el `description`. |
| D5 | `preparacion-datos-geoespaciales:86` (residuo de `cr2.md`) ya se corrigió en esta sesión; no hay acción. |
| D6 | Los 9 `agents/openai.yaml` que quedan en `skills/skill-globales/` (el décimo estaba en `examples/playwright/`, hoy ausente del disco) se eliminan solo con confirmación expresa (P06). Si no se confirma, se conservan. |
| D7 | Respaldo único antes de editar (P01). Ninguna eliminación sin respaldo verificado. |
| D8 | Este plan no sincroniza el perfil de usuario ni alinea rectores (`README.md`, `CHANGELOG.md`); son pasos del «Flujo de cierre» que requieren su propia solicitud. |

## Fuera de alcance

- Hallazgos de las secciones 1–3 que la sección 4 no recoge: restos de versión en `descubrir-definir-proyecto` (`metadata.version`), solapamiento de `ponytail` y párrafos densos de `alinear-rectores-proyecto` y `auditar-contratos-proyecto`.
- Las insignias y menciones de «Codex» y «Claude Code» en `grill-me/README.md` (salvo las frases de cierre en ruso).
- `connection-and-recovery.md` de `reverse-engineer-anything` (no enlazado desde `SKILL.md`).
- Sincronización al perfil de usuario, alineación de rectores, commits y push.
- Los cambios sin commit ajenos al plan (4 skills, `.ps1`, y la ausencia en disco de `CONTRIBUTING.md`, `SECURITY.md` y `examples/`).

## Trazabilidad

| Prioridad | Hallazgo (sección 4) | Pasos |
|---|---|---|
| P0 | grill-me | P02, P03 |
| P0 | Disparos | P04 |
| P1 | Residuos de proveedor | P05, P06 |
| P1 | Geoespacial | P07, P08 |
| P1 | reverse-engineer-anything | P09 |
| P2 | playwright | P10 |
| P2 | extraer-base-proyecto | P11 |
| P2 | catalogos-stac | P12 |
| — | Verificación global | P13 |

Todos los pasos de edición son independientes entre sí salvo P05 → P10 (mismo `playwright/SKILL.md`) y P07 → P08 (mismas `SKILL.md` geoespaciales). P02–P12 se probaron en orden sobre una copia del estado actual; P13 dio `TOTAL OK (24 archivos)`. Cada script valida su precondición: si se ejecuta dos veces, falla en lugar de duplicar cambios.

---

## P01 — Respaldo (P0, READY)

- **Dependencias:** G0.

```bash
set -e
R=/c/rutinas-local/gen-ai-skills-root/gen-ai-skills
D=/c/rutinas-local/gen-ai-skills-root/respaldo/skills-auditoria_20261215
[ ! -e "$D" ] || { echo "STOP: el respaldo ya existe"; exit 1; }
mkdir -p "$D/skills"
cp -r "$R/skills/skill-globales" "$R/skills/geoespacial" "$D/skills/"
for p in skills/skill-globales skills/geoespacial; do diff -r "$R/$p" "$D/$p" && echo "OK $p"; done
```

- **Esperado:** `OK skills/skill-globales` y `OK skills/geoespacial`, sin salida de `diff`.

## P02 — grill-me: reescritura de SKILL.md (P0, READY)

- **Dependencias:** P01. **Hallazgo:** ruso, campos de herramienta, scratchpad, licencia, disparo invasivo y «No confirmation gate».

```bash
python -I - <<'EOF'
import os
G = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/grill-me'
p = f'{G}/SKILL.md'
t = open(p, encoding='utf-8', newline='').read()
assert t.startswith('---\nname: grill-me\n') and t.count('\n') == 231 and 'MIT License' in t, 'grill-me/SKILL.md no coincide con el estado esperado'
assert 'Matt Pocock' in open(f'{G}/LICENSE', encoding='utf-8').read(), 'LICENSE sin el aviso de Matt Pocock'
NEW = r'''---
name: grill-me
description: "Interrogate the user's request before acting: investigate first, expose assumptions, and settle load-bearing decisions before any task that changes files, runs commands with effects, or performs multi-step work. Also use when the user asks to grill, challenge, clarify, or stress-test a question or plan. Skip reading, explanations, status checks, one-line lookups, and decisions already settled in the conversation."
---

# Grill me

Adapted from Matt Pocock's `grilling` procedure (MIT; see `LICENSE` and the README credits for the other sources). If the client's question tool, its limits or its scratchpad handling matter, read `references/codex.md` first.

## The shape

Map the work as a **design tree**: every decision branches into the decisions that hang off it. Work it in **rounds**. The **frontier** is every decision whose prerequisites are already settled. Ask the whole frontier, wait, then recompute it. A question whose answer hinges on another open question belongs to a later round. Done when the frontier is empty and nothing load-bearing is left silently assumed.

## The order

1. **Draft `plan.md`** in the session's temporary workspace, or in the conversation when there is none. Write the task as understood now, guesses included and marked as guesses.
2. **Phase 0 — recon**, then the **rounds**.
3. **Rewrite `plan.md`** from the answers and say in two or three lines what changed. A plan that comes back identical means the rounds asked nothing that mattered; say so.
4. **Start the work** within the scope the answers settled. Respect the project's authorization rules: actions they reserve for explicit approval (commits, deletions, publishing, anything that leaves the machine) still need it.

`plan.md` is kept to a page, with these sections:

- **What was asked:** verbatim, as worded.
- **What changes:** files and what changes in each.
- **What stays untouched:** nearby things left as they are.
- **How I will verify:** the command, test or snapshot that gives an answer.
- **Decided in the interview:** decision — chosen option — why, one line each.
- **Assumptions and open questions:** what stayed unresolved and how I am reading it.

## Phase 0 — the assumptions ledger

Before asking anything, find out: read the code, query the indexes, run the cheap command. Then post one list of everything resolved alone, with a source on every line:

```markdown
## Assumptions ledger
_Correct me in one reply. Anything left uncommented counts as confirmed._
1. <assumption> — source: <path / index entry / command output>
```

Corrections that open real questions become decisions in the rounds. Skip this phase only when there is nothing to inspect, and say that you skipped it.

## The rounds

Each round is one call to the client's interactive question tool. If the tool limits questions per call, a wide frontier takes several calls and is still one round.

- **Load-bearing** decisions (a wrong answer costs a migration, a rewrite, a security hole or the user's trust) go to the tool, one per question, each with a line naming what breaks if we guess wrong.
- **Cosmetic** decisions (renameable or swappable later) go out as one plain-text list, each with a recommendation; silence is acceptance. If the "what breaks" line comes out vague, the decision is cosmetic.
- **Explore before you rank:** when the goal is not yet known, the round surfaces intent instead of offering a menu.

Each question has 2–4 concrete, mutually exclusive options, the recommendation first and labelled `(Recommended)`, and states the consequence of each option rather than restating it. No recommendation means the question is not understood yet.

Between rounds, when something moved, print **Understood** (settled facts), **Assumptions** (each marked *verified* or *guess*) and **Risks → questions**. When every answer matched the recommendation, print one line, "no objections", and treat it as a signal.

The user can say **"accept all recommendations"** at any point: every open decision locks at its recommendation, logged in the plan. Mention it when the load-bearing questions pass six; never offer it as an option.

## Facts are my job; decisions are the user's

Never ask what a search, a file, an index or a command can answer; find it and ask about the decision it exposes. Run lookups that are not prerequisites in parallel with the round.

## When to stop

- **The frontier empties.** The normal ending.
- **The user says stop** ("enough", "go ahead", "do it", or the same in their language). Stop at once, move unresolved branches into *Assumptions* in `plan.md`, and start.
- **The question is ungrillable** (how something should feel or look). Build a throwaway version, look at it, and come back with the answer in one line.
- **The scope is too large.** Propose splitting first, then grill one piece.

## Do not grill

Reading, explaining, status, one-line lookups, and anything already decided in this conversation. Re-grilling a decision the user just made is not listening.
'''
open(p, 'w', encoding='utf-8', newline='\n').write(NEW)
print('OK')
EOF
```

- **Esperado:** `OK`.

## P03 — grill-me: adaptaciones de cliente y README (P0, READY)

- **Dependencias:** P02.

```bash
python -I - <<'EOF'
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico', o[:60])
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
G = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/grill-me'
c = f'{G}/references/codex.md'
sub(c, '# Codex adaptations\n', '# Client adaptations\n\n## Codex\n')
sub(c, '  question round, or a pause.\n', '''  question round, or a pause.

## Structured question tools

When the client's question tool exposes these fields, apply them:

- At most four questions per call; a wider frontier takes back-to-back calls
  in the same round.
- A `header` of 12 characters or fewer, and option labels of 1–5 words.
- Free-form answers arrive through the tool's automatic "Other"; never add an
  "Other" option manually.
- Use `preview` when the options are things to look at: layouts, message
  formats, competing snippets, directory shapes.
- Draft `plan.md` in the session scratchpad directory named in the system
  prompt, when there is one.
''')
r = f'{G}/README.md'
sub(r, '| `принимаю все рекомендации` (accept all recommendations) |', '| `accept all recommendations` |')
sub(r, '| `делай` (do it), `поехали` (let\'s go), or `хватит` (enough) |', '| `do it`, `go ahead`, or `enough` (or the same in your language) |')
print('OK')
EOF
```

- **Esperado:** `OK`.

## P04 — Disparos (P0, READY)

- **Dependencias:** P01. Añade exclusiones a `ingenieria-software` y `descubrir-definir-proyecto`, y «Usar cuando…» a `descubrir-definir-proyecto` y `retomar-sesion-proyecto`.

```bash
python -I - <<'EOF'
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico', o[:60])
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
S = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales'
sub(f'{S}/ingenieria-software/SKILL.md', 'respeta las instrucciones locales del proyecto."', 'respeta las instrucciones locales del proyecto. No usar para auditar artefactos existentes (auditoria-software) ni para planificar cambios (planificar-cambios)."')
sub(f'{S}/descubrir-definir-proyecto/SKILL.md', 'afecta el alcance o la aceptación. Opera en solo lectura.\n', 'afecta el alcance o la aceptación. Opera en solo lectura. Usar cuando una idea, un cambio de decisión o una definición todavía no permiten fijar alcance ni criterios de aceptación. No usar para ideas de negocio (descubrir-oportunidad-negocio).\n')
sub(f'{S}/retomar-sesion-proyecto/SKILL.md', 'identifica decisiones, pendientes, bloqueos y la próxima acción sin modificar archivos.\n', 'identifica decisiones, pendientes, bloqueos y la próxima acción sin modificar archivos. Usar cuando se reanuda un proyecto en una sesión nueva, tras una interrupción o al cambiar de agente.\n')
print('OK')
EOF
```

- **Esperado:** `OK`.

## P05 — Residuos de proveedor (P1, READY)

- **Dependencias:** P01. Quita `model: sonnet` y la convención «in this repo» de `playwright`.

```bash
python -I - <<'EOF'
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico', o[:60])
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
S = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales'
sub(f'{S}/consolidar-sesion-proyecto/SKILL.md', '\nmodel: sonnet\n---\n', '\n---\n')
sub(f'{S}/playwright/SKILL.md', '- When capturing artifacts in this repo, use `output/playwright/` and avoid introducing new top-level artifact folders.\n', '- When capturing artifacts, use one dedicated output folder (for example `output/playwright/`) and avoid introducing new top-level artifact folders.\n')
sub(f'{S}/playwright/references/workflows.md', 'In this repo, run commands from `output/playwright/<label>/` to keep artifacts contained.\n', 'Run commands from a dedicated output folder (for example `output/playwright/<label>/`) to keep artifacts contained.\n')
print('OK')
EOF
```

- **Esperado:** `OK`.

## P06 — Eliminar los agents/openai.yaml (P1, REQUIRES_CONFIRMATION)

- **Dependencias:** P01 y la frase «elimina los openai.yaml» del usuario. Sin ella, omitir.

```bash
set -e
R=/c/rutinas-local/gen-ai-skills-root/gen-ai-skills
D=/c/rutinas-local/gen-ai-skills-root/respaldo/skills-auditoria_20261215
cd "$R/skills/skill-globales"
n=$(find . -path '*/agents/openai.yaml' | wc -l)
[ "$n" = 9 ] || { echo "STOP: se esperaban 9 y hay $n"; exit 1; }
for f in $(find . -path '*/agents/openai.yaml'); do cmp -s "$f" "$D/skills/skill-globales/$f" || { echo "STOP: sin respaldo de $f"; exit 1; }; done
find . -path '*/agents/*' ! -name openai.yaml -type f | grep . && { echo "STOP: agents/ tiene otros archivos"; exit 1; }
find . -path '*/agents/openai.yaml' -delete
find . -type d -name agents -empty -delete
echo "QUEDAN $(find . -path '*/agents/openai.yaml' | wc -l)"
```

- **Esperado:** `QUEDAN 0`.

## P07 — Geoespacial: quitar «Propósito» y «USAR CUANDO» (P1, READY)

- **Dependencias:** P01. Esas dos secciones repiten el `description`.

```bash
python -I - <<'EOF'
R = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/geoespacial'
dirs = ['analisis-espaciotemporal', 'analisis-terreno-proximidad', 'catalogos-stac', 'deep-learning-geoespacial',
        'modelamiento-geoespacial', 'preparacion-datos-geoespaciales', 'reproducibilidad-geoespacial', 'teledeteccion-optica']
for d in dirs:
    p = f'{R}/{d}/SKILL.md'
    L = open(p, encoding='utf-8', newline='').read().split('\n')
    assert L[0] == '---' and L[2].startswith('description: ') and L[3] == '---', d + ': frontmatter inesperado'
    assert L[7] == '## Propósito' and L[9] == '' and L[10] == '## USAR CUANDO' and L[12] == '' and L[13] == '## NO USAR CUANDO', d + ': estructura inesperada'
    assert L[8].strip()[:40] in L[2], d + ': el description no contiene el Propósito'
    del L[7:13]
    open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
    print('OK', d)
EOF
```

- **Esperado:** 8 líneas `OK <skill>`.

## P08 — Geoespacial: Chile, incendios y restos (P1, READY)

- **Dependencias:** P07.

```bash
python -I - <<'EOF'
import os
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico', o[:60])
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
def new(p, text):
    assert not os.path.exists(p), p + ' ya existe'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8', newline='\n').write(text)
R = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/geoespacial'

# analisis-espaciotemporal: fuentes de Chile a references/
p = f'{R}/analisis-espaciotemporal/SKILL.md'
t = open(p, encoding='utf-8', newline='').read()
a = t.index('Fuentes de referencia habituales para Chile:\n')
b = t.index('\n\n### 3. Definir reglas de agregación temporal')
lista = t[a:b].split('\n', 1)[1]
assert lista.count('\n- ') == 3 and lista.startswith('- **ERA5**'), 'lista de fuentes inesperada'
new(f'{R}/analisis-espaciotemporal/references/fuentes-ejemplo-chile.md',
    '# Fuentes de referencia: ejemplo Chile\n\nInventario de ejemplo para un estudio de incendios en Chile. Complementa el paso 2 de `analisis-espaciotemporal`.\n\n' + lista + '\n')
sub(p, t[a:b], 'Ejemplo de inventario de fuentes (reanálisis, óptica, fuego activo y registros oficiales): `references/fuentes-ejemplo-chile.md`.')

# preparacion-datos-geoespaciales: CRS de Chile a references/
p = f'{R}/preparacion-datos-geoespaciales/SKILL.md'
new(f'{R}/preparacion-datos-geoespaciales/references/crs-ejemplo-chile.md',
    '# CRS de trabajo: ejemplo Chile\n\nPara Chile: EPSG:32719 (UTM zona 19S) o EPSG:5361 (SIRGAS-Chile). Complementa el paso 2 de `preparacion-datos-geoespaciales`.\n')
sub(p, 'Para Chile: EPSG:32719 (UTM zona 19S) o EPSG:5361 (SIRGAS-Chile). ', 'Por ejemplo, la zona UTM del área o el sistema geodésico oficial del país (ejemplo para Chile en `references/crs-ejemplo-chile.md`). ')

# modelamiento-geoespacial: regla de tesis y ejemplo comunal
p = f'{R}/modelamiento-geoespacial/SKILL.md'
sub(p, '- Distinguir: el modelo valida el dataset, no constituye el aporte principal del análisis.\n', '')
sub(p, 'Un resultado sobre una sola comuna piloto no es generalizable a otras comunas sin evidencia adicional.', 'Un resultado sobre una sola área piloto no es generalizable a otras áreas sin evidencia adicional.')

# deep-learning-geoespacial: resto heredado
sub(f'{R}/deep-learning-geoespacial/SKILL.md', '\n\n## Restricción de alcance\nEsta skill no crea ni incorpora una skill SAR/radar.\n', '\n')

# teledeteccion-optica: fórmulas a tabla e incendios a references/
p = f'{R}/teledeteccion-optica/SKILL.md'
sub(p, 'La nubosidad es el principal problema en teledetección óptica para análisis de incendios, donde el humo agrava la situación. Para Sentinel-2:', 'La nubosidad es el principal problema en teledetección óptica; el humo lo agrava. Para Sentinel-2:')
t = open(p, encoding='utf-8', newline='').read()
a = t.index('Los índices combinan bandas para destacar')
b = t.index('\n\nPara Sentinel-2: NIR = B8')
assert t[a:b].count('- **') == 5, 'bloque de índices inesperado'
sub(p, t[a:b], '''Documentar siempre sensor, bandas y fórmula exacta.

| Índice | Fórmula | Indica |
|---|---|---|
| NDVI | (NIR − Red) / (NIR + Red) | Vigor de la vegetación; valores bajos: suelo desnudo, vegetación seca, área quemada o nieve |
| NDWI | (Green − NIR) / (Green + NIR) | Agua en la vegetación y en cuerpos de agua superficiales |
| NDMI | (NIR − SWIR) / (NIR + SWIR) | Humedad de la vegetación; proxy de la condición del combustible |
| NBR | (NIR − SWIR2) / (NIR + SWIR2) | Área quemada: valores bajos o negativos |
| dNBR | NBR_pre − NBR_post | Severidad de la quema; requiere imágenes pre y post de una época similar del año |''')
t = open(p, encoding='utf-8', newline='').read()
a = t.index('### 4. Distinguir ignición, fuego activo y área quemada\n')
b = t.index('### 7. Validar cobertura y calidad\n')
bloque = t[a:b]
assert bloque.count('### ') == 3 and '### 5. Interpretar VIIRS' in bloque and '### 6. Área quemada' in bloque, 'secciones de incendios inesperadas'
cuerpo = bloque.replace('### 4. ', '## ').replace('### 5. ', '## ').replace('### 6. ', '## ').rstrip('\n') + '\n'
new(f'{R}/teledeteccion-optica/references/incendios.md',
    '# Incendios: ignición, fuego activo y área quemada\n\nComplemento de `teledeteccion-optica`. Leer cuando el análisis involucre incendios.\n\n' + cuerpo)
sub(p, bloque + '### 7. Validar cobertura y calidad\n', '### 4. Análisis de incendios\nSi la pregunta involucra incendios, leer `references/incendios.md` antes de etiquetar eventos: distingue ignición, fuego activo (VIIRS) y área quemada.\n\n### 5. Validar cobertura y calidad\n')
print('OK')
EOF
```

- **Esperado:** `OK`.

## P09 — reverse-engineer-anything (P1, READY)

- **Dependencias:** P01. Un solo enrutador, REA definido, sección de salida y partición de `native-and-artifacts.md`.

```bash
python -I - <<'EOF'
import os
S = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/reverse-engineer-anything'
p = f'{S}/SKILL.md'
t = open(p, encoding='utf-8', newline='').read()
assert t.count('\n') == 47 and '## Read only the relevant guide' in t, 'SKILL.md no coincide con el estado esperado'
q = f'{S}/references/native-and-artifacts.md'
L = open(q, encoding='utf-8', newline='').read().split('\n')
assert L[0] == '# Native, managed, and packaged artifacts' and L[14] == '' and L[15] == '## Apple app resources' and L[283] == '' and L[284] == '## Native targets', 'puntos de corte inesperados'
o = f'{S}/references/offline-artifact-formats.md'
assert not os.path.exists(o), o + ' ya existe'
open(o, 'w', encoding='utf-8', newline='\n').write(
    '# Offline artifact formats\n\nStatic metadata readers that need no live session. Read only the section for the target format.\n\n'
    + '\n'.join(L[15:283]) + '\n')
nota = ['Offline metadata of specific formats (Apple resources, Go, Rust, IL2CPP, PE and', 'ELF tables, crash reports, kernel modules, pyc, BEAM, SQLite, WASM, APK', 'signatures) lives in [offline-artifact-formats.md](offline-artifact-formats.md).', '']
open(q, 'w', encoding='utf-8', newline='\n').write('\n'.join(L[:15] + nota + L[284:]))
DESC = t.split('\n')[2]
assert DESC.startswith('description: ')
NEW = '---\nname: reverse-engineer-anything\n' + DESC + '\n---\n' + r'''
# REA

REA (Reverse Engineer Anything) is the external tool server this skill drives;
its tools, such as `close_binary`, exist only once the client has it connected.

Use REA when a claim depends on a shipped binary or package, decompilation,
requested runtime evidence, or comparison with behavior not established by
available source. For ordinary analysis of a complete source repository, use
normal repository tools and do not run REA readiness or provider commands.

## Route by need

Read the matching file in full before acting. Paths are relative to this skill.

| Need | Read |
|---|---|
| Before the first REA tool call, when REA tools may not be available, or after a tool failure | [references/connect-only-when-needed.md](references/connect-only-when-needed.md) |
| Choose the first tool for a given target type | [references/route-the-target.md](references/route-the-target.md) |
| Keep results small and page evidence | [references/work-summary-first.md](references/work-summary-first.md) |
| A request that spans several features or subsystems | [references/plan-broader-investigations.md](references/plan-broader-investigations.md) |
| Native binaries, managed assemblies, packages, and extraction | [references/native-and-artifacts.md](references/native-and-artifacts.md) |
| Offline metadata of a specific format (Apple resources, Go, Rust, PE/ELF tables, crash reports, pyc, BEAM, SQLite, WASM, APK signatures) | [references/offline-artifact-formats.md](references/offline-artifact-formats.md) |
| ASARs, extracted JavaScript, feature tracing, and version comparison | [references/javascript-applications.md](references/javascript-applications.md) |
| Android APK declarations, classes, methods, and static references | [references/android-applications.md](references/android-applications.md) |
| Native instrumentation, debugger and process capture; browser/Electron observation; static/runtime comparison | [references/runtime-observation.md](references/runtime-observation.md) |
| Evidence paging, comparisons, residual unknowns, and verification | [references/evidence-workflows.md](references/evidence-workflows.md) |
| Agent environments (AgentEnv bundles) of a web application, from a live instance or a HAR | [references/environments.md](references/environments.md) |

## Finish the task

Close an opened native session with `close_binary` when the investigation is
complete. When the user asks to build something, use normal coding tools and
separate observed behavior from design choices.

## Output

- **Answer:** the finding in plain language, in one paragraph.
- **Evidence:** each claim tied to returned evidence (tool, target, ID or offset).
- **Unknowns:** what the evidence does not establish.
- **Next step:** the smallest call or check that would resolve the main unknown.
'''
open(p, 'w', encoding='utf-8', newline='\n').write(NEW)
print('OK')
EOF
```

- **Esperado:** `OK`.

## P10 — playwright: instalación duplicada y salida (P2, READY)

- **Dependencias:** P05.

```bash
python -I - <<'EOF'
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico', o[:60])
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
p = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/playwright/SKILL.md'
sub(p, 'If the user prefers a global install, this is also valid:\n\n```bash\nnpm install -g @playwright/cli@latest\nplaywright-cli --help\n```\n\n', '')
sub(p, '- Default to CLI commands and workflows, not Playwright test specs.\n', '''- Default to CLI commands and workflows, not Playwright test specs.

## Output

Report briefly:

- The commands run, in order, and the page or flow they reached.
- Artifacts saved (screenshots, PDFs, traces) with their paths.
- What was verified on the page and what could not be checked (stale refs, blocked pages, missing `npx`).
''')
print('OK')
EOF
```

- **Esperado:** `OK`.

## P11 — extraer-base-proyecto (P2, READY)

- **Dependencias:** P01. Título sin versión, pasos 4–5 en listas y sección de salida.

```bash
python -I - <<'EOF'
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico', o[:60])
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
p = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/skill-globales/extraer-base-proyecto/SKILL.md'
sub(p, '# Extraer base de proyecto — v0.1.0\n', '# Extraer base de proyecto\n')
t = open(p, encoding='utf-8', newline='').read()
L = t.split('\n')
assert L[18].startswith('4. Redactar ANALYSIS.md') and L[19].startswith('5. Crear un directorio nuevo fuera del original'), 'lineas 19-20 inesperadas'
sub(p, L[18] + '\n' + L[19] + '\n', '''4. Redactar los tres documentos con la plantilla de `assets/plantilla_base.md`:
   - `ANALYSIS.md`: problema, actores, objetivos, alcance, entregables, restricciones, hechos y preguntas.
   - `DESIGN.md`: diseño conceptual (capacidades, entradas/salidas, relaciones y límites), no arquitectura física.
   - `REQUIREMENTS.md`: RF/RNF con prioridad, criterio de aceptación, origen y estado. Los requisitos inferidos son candidatos, no restricciones vinculantes.
   - No trasladar nombres de herramientas, algoritmos, formatos específicos ni fases salvo mandato vinculante o autorización explícita. No ocultar compromisos del mandato para simular neutralidad.
5. Crear un directorio nuevo fuera del original, sin enlaces simbólicos, con `paquete/` y `auditoria_privada/` separados:
   - `paquete/`: los tres archivos anteriores, `OPEN_QUESTIONS.md`, `MANIFEST.json` (solo archivos entregados, hashes, perfil y versión de extracción) y `PROMPT.md` (copia íntegra del recurso). Usar identificadores opacos de origen; no exponer rutas ni decisiones excluidas.
   - `auditoria_privada/`: `TRACEABILITY.csv` (id, afirmación, fuente, localizador, hash, autoridad, clasificación, decisión de transferencia, motivo), `EXCLUSIONS.md`, `VALIDATION.md` y manifiesto de fuentes.
   - No copiar originales salvo autorización; si contienen soluciones, advertir el anclaje.
''')
sub(p, 'No implementar ni modificar el proyecto original sin autorización.\n', '''No implementar ni modificar el proyecto original sin autorización.

## Salida
- Modalidad ejecutada y ruta del directorio creado.
- Resultado de VALIDAR por criterio (PASS, FAIL o PROVISIONAL) y cobertura.
- Fuentes faltantes, conflictos de mandato y preguntas abiertas.
- Siguiente paso: REDISEÑAR en una sesión nueva o resolver lo que bloquea la validación.
''')
print('OK')
EOF
```

- **Esperado:** `OK`.

## P12 — catalogos-stac (P2, READY)

- **Dependencias:** P01.

```bash
python -I - <<'EOF'
def sub(p, o, n):
    t = open(p, encoding='utf-8', newline='').read()
    assert t.count(o) == 1, (p, 'old_text no unico', o[:60])
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(o, n))
sub('C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills/geoespacial/catalogos-stac/SKILL.md', 'items = list(results.get_items())', 'items = list(results.items())')
print('OK')
EOF
```

- **Esperado:** `OK`.

## P13 — Verificación global (P0, READY)

- **Dependencias:** P02–P12 (P06 opcional).

```bash
python -I - <<'EOF'
import os, re
R = 'C:/rutinas-local/gen-ai-skills-root/gen-ai-skills/skills'
S, G = f'{R}/skill-globales', f'{R}/geoespacial'
def rd(p): return open(p, encoding='utf-8', newline='').read()
fails = []
def chk(cond, msg):
    if not cond: fails.append(msg)
gm = rd(f'{S}/grill-me/SKILL.md')
chk(gm.count('\n') < 100, 'grill-me >= 100 lineas')
for f in ('SKILL.md', 'README.md', 'references/codex.md'):
    chk(not re.search('[\u0400-\u04FF]', rd(f'{S}/grill-me/{f}')), f'grill-me/{f} con texto en ruso')
for s in ('Invoke automatically', 'No confirmation gate', 'MIT License', 'header` ≤ 12', 'system\nprompt', '**four**'):
    chk(s not in gm, f'grill-me/SKILL.md contiene: {s}')
chk('## Structured question tools' in rd(f'{S}/grill-me/references/codex.md'), 'codex.md sin seccion de herramientas estructuradas')
def desc(p): return rd(p).split('\n')[2]
chk('No usar para auditar' in desc(f'{S}/ingenieria-software/SKILL.md'), 'ingenieria-software sin exclusion')
d = desc(f'{S}/descubrir-definir-proyecto/SKILL.md')
chk('Usar cuando' in d and 'No usar para ideas de negocio' in d, 'descubrir-definir-proyecto sin disparo')
chk('Usar cuando' in desc(f'{S}/retomar-sesion-proyecto/SKILL.md'), 'retomar-sesion-proyecto sin Usar cuando')
chk('\nmodel:' not in rd(f'{S}/consolidar-sesion-proyecto/SKILL.md').split('\n---\n')[0], 'consolidar conserva model:')
pw = rd(f'{S}/playwright/SKILL.md')
chk('in this repo' not in pw.lower() and 'in this repo' not in rd(f'{S}/playwright/references/workflows.md').lower(), 'playwright conserva in this repo')
chk('If the user prefers a global install' not in pw and '## Output' in pw, 'playwright: instalacion duplicada o sin salida')
dirs = ['analisis-espaciotemporal', 'analisis-terreno-proximidad', 'catalogos-stac', 'deep-learning-geoespacial',
        'modelamiento-geoespacial', 'preparacion-datos-geoespaciales', 'reproducibilidad-geoespacial', 'teledeteccion-optica']
for x in dirs:
    t = rd(f'{G}/{x}/SKILL.md')
    chk('## Propósito' not in t and '## USAR CUANDO' not in t and '## NO USAR CUANDO' in t, f'{x}: secciones redundantes')
    chk(not [l for l in t.split('\n') if re.search('chile|conaf', l, re.I) and 'references/' not in l], f'{x}: menciona Chile o CONAF')
chk('aporte principal' not in rd(f'{G}/modelamiento-geoespacial/SKILL.md'), 'modelamiento conserva regla de tesis')
chk('Restricción de alcance' not in rd(f'{G}/deep-learning-geoespacial/SKILL.md'), 'deep-learning conserva resto heredado')
chk('get_items' not in rd(f'{G}/catalogos-stac/SKILL.md'), 'catalogos-stac conserva get_items')
te = rd(f'{G}/teledeteccion-optica/SKILL.md')
chk('| NDVI |' in te and '- **NDVI**' not in te, 'teledeteccion sin tabla de indices')
for x, f in (('analisis-espaciotemporal', 'fuentes-ejemplo-chile.md'), ('preparacion-datos-geoespaciales', 'crs-ejemplo-chile.md'), ('teledeteccion-optica', 'incendios.md')):
    chk(os.path.isfile(f'{G}/{x}/references/{f}') and f'references/{f}' in rd(f'{G}/{x}/SKILL.md'), f'{x}: falta references/{f} o su enlace')
ra = rd(f'{S}/reverse-engineer-anything/SKILL.md')
chk('## Output' in ra and 'REA (Reverse Engineer Anything)' in ra and '## Read only the relevant guide' not in ra, 'reverse-engineer: enrutador, REA o salida')
for l in re.findall(r'\]\((references/[^)#]+)\)', ra):
    chk(os.path.isfile(f'{S}/reverse-engineer-anything/{l}'), f'reverse-engineer: enlace roto {l}')
chk(len(rd(f'{S}/reverse-engineer-anything/references/native-and-artifacts.md')) < 25000, 'native-and-artifacts.md sigue >= 25 K')
eb = rd(f'{S}/extraer-base-proyecto/SKILL.md')
chk('v0.1.0' not in eb and '## Salida' in eb and '4. Redactar los tres documentos' in eb and '   - `auditoria_privada/`' in eb, 'extraer-base: version, salida o listas')
tocados = [f'{S}/grill-me/SKILL.md', f'{S}/grill-me/README.md', f'{S}/grill-me/references/codex.md',
           f'{S}/ingenieria-software/SKILL.md', f'{S}/descubrir-definir-proyecto/SKILL.md', f'{S}/retomar-sesion-proyecto/SKILL.md',
           f'{S}/consolidar-sesion-proyecto/SKILL.md', f'{S}/playwright/SKILL.md', f'{S}/playwright/references/workflows.md',
           f'{S}/reverse-engineer-anything/SKILL.md', f'{S}/reverse-engineer-anything/references/native-and-artifacts.md',
           f'{S}/reverse-engineer-anything/references/offline-artifact-formats.md', f'{S}/extraer-base-proyecto/SKILL.md',
           f'{G}/analisis-espaciotemporal/references/fuentes-ejemplo-chile.md', f'{G}/preparacion-datos-geoespaciales/references/crs-ejemplo-chile.md',
           f'{G}/teledeteccion-optica/references/incendios.md'] + [f'{G}/{x}/SKILL.md' for x in dirs]
for p in tocados:
    b = open(p, 'rb').read()
    chk(not b.startswith(b'\xef\xbb\xbf') and b'\r' not in b and b.endswith(b'\n') and not b.endswith(b'\n\n') and not re.search(rb'[ \t]\n', b), 'formato: ' + p)
print('\n'.join('FAIL ' + f for f in fails) if fails else f'TOTAL OK ({len(tocados)} archivos)')
EOF
cd /c/rutinas-local/gen-ai-skills-root/gen-ai-skills && git diff --check -- skills/ && echo DIFFCHECK_OK
find skills/skill-globales -path '*/agents/openai.yaml' | wc -l
```

- **Esperado:** `TOTAL OK (24 archivos)`, `DIFFCHECK_OK` y `0` si P06 se ejecutó, o `9` si se omitió.
