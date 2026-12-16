# Auditoría y ranking de skills de `gen-ai-skills`

- **Fecha:** 2026-12-15
- **Alcance:** 30 skills de `skills/` (`skill-globales`, `geoespacial`, `emprendimiento`, `academia`). Excluye `respaldo/` y las copias archivadas.
- **Método:** lectura completa de cada `SKILL.md`. De `references/` y `assets/` solo se midió el tamaño, sin leer su contenido.
- **Modo:** solo lectura; no se modificó ningún archivo auditado.
- **Estado de partida:** posterior a la ejecución de `docs/plans/PLAN_actualizacion_skills.md` (P01–P13).

## Rúbrica

Cada criterio se puntúa de 0 a 5:

| Código | Criterio | Peso |
|---|---|---|
| D | Disparo: el `description` dice cuándo usar el skill y cuándo no, sin solaparse con otros | ×1 |
| E | Estructura y redacción | ×1 |
| R | Reglas y restricciones | ×1 |
| C | Controles de calidad | ×1 |
| P | Portabilidad entre modelos | ×1.5 |
| Ef | Eficiencia de tokens | ×1.5 |
| S | Formato de salida | ×1 |

El total es la suma ponderada dividida por 8. La columna «Tok» indica los tokens aproximados del `SKILL.md` (caracteres ÷ 4). Los puntajes son juicio del auditor sobre la rúbrica.

## 1. Ranking

| # | Skill | D | E | R | C | P | Ef | S | Total | Tok | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ponytail | 5 | 5 | 5 | 4 | 5 | 5 | 4 | 4.8 | 870 | Modelo a seguir: corto, imperativo, con salida |
| 2 | validar-oportunidad-comercial | 4 | 4 | 5 | 4 | 5 | 5 | 5 | 4.6 | 400 | Umbrales definidos antes de observar; prohíbe acciones externas |
| 3 | evaluar-negocio-mediano-plazo | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 4.5 | 570 | Marca «N/D» sin inventar ponderación |
| 4 | definir-mvp-negocio | 4 | 4 | 4 | 3 | 5 | 5 | 5 | 4.4 | 420 | Claro; sin «no usar» explícito |
| 5 | evaluar-monetizacion-corto-plazo | 4 | 3 | 5 | 5 | 5 | 4 | 5 | 4.4 | 820 | Buen control de faltantes; párrafos densos |
| 6 | auditoria-software | 4 | 4 | 5 | 5 | 4 | 4 | 5 | 4.4 | 1190 | Plantilla de hallazgos ejemplar |
| 7 | find-skills | 4 | 5 | 4 | 4 | 4 | 5 | 4 | 4.3 | 330 | Mínimo; sin cláusula de «no usar» |
| 8 | planificar-cambios | 4 | 4 | 5 | 4 | 4 | 4 | 5 | 4.3 | 920 | Bien dividido; se solapa con grill-me |
| 9 | catalogos-stac | 5 | 4 | 4 | 4 | 5 | 4 | 4 | 4.3 | 1130 | Correcto; usa `get_items()`, obsoleto |
| 10 | precheck-publica-repo | 5 | 4 | 4 | 5 | 4 | 3 | 5 | 4.2 | 1460 | Severidades claras; búsquedas extensas |
| 11 | descubrir-oportunidad-negocio | 3 | 4 | 4 | 4 | 5 | 4 | 5 | 4.2 | 570 | Se solapa con descubrir-definir-proyecto |
| 12 | evaluacion-cruzada-tesis | 5 | 4 | 5 | 5 | 4 | 3 | 4 | 4.2 | 1790 | Controles fuertes; referencia local («base MTI») |
| 13 | emprendimiento (enrutador) | 4 | 3 | 4 | 3 | 5 | 5 | 4 | 4.1 | 550 | La línea 21 repite el formato de salida |
| 14 | analisis-terreno-proximidad | 5 | 4 | 4 | 3 | 5 | 4 | 3 | 4.1 | 420 | Salida vaga |
| 15 | deep-learning-geoespacial | 5 | 3 | 4 | 4 | 5 | 4 | 3 | 4.1 | 470 | Restos heredados (líneas 42-43) |
| 16 | reproducibilidad-geoespacial | 4 | 4 | 4 | 4 | 5 | 3 | 5 | 4.1 | 1250 | Salida concreta; explica cosas sabidas |
| 17 | descubrir-definir-proyecto | 3 | 4 | 4 | 4 | 4 | 5 | 4 | 4.1 | 880 | Sin «usar cuando»; se solapa con otras 2 |
| 18 | retomar-sesion-proyecto | 3 | 4 | 5 | 5 | 4 | 3 | 5 | 4.1 | 1640 | Sólido; `description` sin «cuándo» |
| 19 | alinear-rectores-proyecto | 4 | 3 | 5 | 5 | 4 | 3 | 5 | 4.1 | 1620 | Riguroso; líneas muy densas |
| 20 | consolidar-sesion-proyecto | 5 | 3 | 5 | 5 | 2 | 4 | 5 | 4.0 | 1390 | `model: sonnet` en el frontmatter |
| 21 | auditar-contratos-proyecto | 5 | 3 | 4 | 5 | 4 | 3 | 4 | 3.9 | 1180 | Matriz de 10.8 K caracteres |
| 22 | ingenieria-software | 2 | 4 | 4 | 4 | 4 | 4 | 4 | 3.8 | 1020 | Disparo que cubre todo el software |
| 23 | preparacion-datos-geoespaciales | 4 | 3 | 4 | 5 | 4 | 3 | 4 | 3.8 | 1510 | Supuestos de Chile; residuo de `cr2.md` |
| 24 | modelamiento-geoespacial | 4 | 4 | 3 | 4 | 4 | 3 | 4 | 3.7 | 1510 | Regla de tesis presentada como universal |
| 25 | analisis-espaciotemporal | 4 | 4 | 4 | 5 | 3 | 3 | 3 | 3.6 | 1710 | Atado a incendios en Chile |
| 26 | teledeteccion-optica | 4 | 4 | 4 | 4 | 3 | 2 | 4 | 3.4 | 1940 | Material de libro de texto (fórmulas de índices) |
| 27 | extraer-base-proyecto | 4 | 2 | 4 | 4 | 4 | 3 | 3 | 3.4 | 1260 | Muros de texto |
| 28 | playwright | 4 | 3 | 4 | 3 | 3 | 3 | 2 | 3.1 | 920 | Instalación duplicada; sin formato de salida |
| 29 | reverse-engineer-anything | 4 | 3 | 3 | 3 | 2 | 2 | 2 | 2.6 | 680 | Depende de REA; referencias de ~34 K tokens |
| 30 | grill-me | 2 | 2 | 2 | 4 | 1 | 1 | 3 | 2.0 | 2600 | Ruso, campos de una herramienta concreta, disparo invasivo |

### Evidencia de los puntajes ≤ 2

Rutas relativas a `skills/skill-globales/` salvo que se indique otra cosa.

- **grill-me**
  - **Disparo:** «Invoke automatically for every such request» (`grill-me/SKILL.md:3`).
  - **Estructura:** texto en ruso en las líneas 61-79, 89-90, 118, 135, 149-160 y 179.
  - **Reglas:** «No confirmation gate» (`:52-56`) choca con el `AGENTS.md` del repositorio, que exige autorización explícita, y con `planificar-cambios`, que no ejecuta.
  - **Portabilidad:** exige campos propios de una herramienta de preguntas concreta: `header` ≤ 12, «Other» automático y `preview` (`:138-142`). También fija un límite de 4 preguntas (`:104`) y usa el scratchpad del prompt de sistema (`:44`).
  - **Eficiencia:** 232 líneas, de las cuales la licencia MIT ocupa `:207-231` y las atribuciones `:17-21`.
- **reverse-engineer-anything**
  - **Portabilidad:** depende de herramientas REA (`close_binary`, `:47`), y REA nunca se define.
  - **Eficiencia:** `references/` suma 135 K caracteres; solo `native-and-artifacts.md` pesa 38 K.
  - **Salida:** solo pide explicar «in plain language» (`:44`).
- **consolidar-sesion-proyecto:** `model: sonnet` (`SKILL.md:4`).
- **ingenieria-software:** el `description` de `SKILL.md:3` abarca analizar, diseñar, implementar, probar y mantener. Se solapa con `auditoria-software`, `planificar-cambios` y `ponytail`.
- **extraer-base-proyecto:** `SKILL.md:19-20` tiene unos 900 caracteres por línea.
- **teledeteccion-optica** (`skills/geoespacial/`): `SKILL.md:31-43` explica fórmulas de NDVI, NDWI y NBR que el modelo ya conoce.
- **playwright:** no define qué entregar.

## 2. Top 3 y bottom 3

**Top 3**

- **ponytail:** el disparo dice cuándo activarse (`:3-8`). Las reglas son verificables (`:34-44`), tiene niveles (`:48-52`) y fija el cierre de la respuesta (`:15`).
- **validar-oportunidad-comercial:** exige definir el umbral antes de observar (`:10`). Prohíbe contactar, publicar o gastar sin solicitud (`:12`) y tiene salida de 6 ítems (`:14-21`).
- **evaluar-negocio-mediano-plazo:** «No inventes una ponderación ni un total» (`:12`). La salida separa evidencia y confianza por criterio.

**Bottom 3**

- **grill-me:** ver la evidencia anterior. Además, el `description` (507 caracteres) se activa en casi cualquier tarea.
- **reverse-engineer-anything:** tiene dos enrutadores que se solapan (`:14-23` y `:25-40`) y referencias desproporcionadas para un `SKILL.md` de 47 líneas.
- **playwright:**
  - La instalación aparece dos veces (`:22-30` y `:56-59`).
  - «When capturing artifacts in this repo, use `output/playwright/`» (`:144` y `references/workflows.md:5`) es una convención de otro repositorio.
  - No tiene formato de salida.

## 3. Hallazgos transversales

1. **Disparos que se pisan.**
   - `grill-me` (automático), `ingenieria-software` (todo el software) y `ponytail` (todo el código) compiten en cualquier tarea.
   - `descubrir-definir-proyecto` y `descubrir-oportunidad-negocio` usan ambos «aclara una idea mediante entrevista».
2. **Residuos de proveedor.**
   - Hay 10 archivos `agents/openai.yaml`.
   - `model: sonnet` en `consolidar-sesion-proyecto`.
   - `grill-me` usa campos de una herramienta concreta.
   - `playwright` arrastra una convención de otro repositorio.
3. **Proyecto filtrado en skills genéricas.**
   - Ejemplos de Chile, incendios y CONAF en `analisis-espaciotemporal:28-32`, `teledeteccion-optica:50` y `modelamiento-geoespacial:59,69`.
   - Además, `evaluacion-cruzada-tesis:30` menciona la «base MTI» y `preparacion-datos-geoespaciales:86` menciona `cr2.md`.
4. **Triple redundancia en geoespacial.** El `description`, `## Propósito` y `## USAR CUANDO` repiten el mismo texto (por ejemplo, `analisis-terreno-proximidad:3,9,12`). La introdujo el paso P03 del plan de actualización, que copió ese texto al `description` sin retirar las secciones.
5. **Idioma y densidad mezclados.**
   - Conviven skills en español y en inglés, y `grill-me` tiene texto en ruso.
   - Quedan restos de versión en `extraer-base-proyecto:5` y `descubrir-definir-proyecto:4-5`.
   - Hay párrafos de más de 600 caracteres en `extraer-base-proyecto`, `alinear-rectores-proyecto` y `auditar-contratos-proyecto`.

## 4. Plan de mejora priorizado (sin aplicar)

| Prioridad | Skill o grupo | Cambio concreto |
|---|---|---|
| P0 | grill-me | Bajar a menos de 100 líneas: traducir el ruso; mover a `references/codex.md` los campos de la herramienta concreta (`:104`, `:138-142`) y la ruta del scratchpad (`:44`); pasar la licencia a un archivo `LICENSE`; quitar «Invoke automatically for every such request»; sustituir «No confirmation gate» por «respeta las reglas de autorización del proyecto». |
| P0 | Disparos | Añadir al `description` de `ingenieria-software`: «No usar para auditar (auditoria-software) ni planificar (planificar-cambios)». Añadir al de `descubrir-definir-proyecto`: «No usar para ideas de negocio (descubrir-oportunidad-negocio)». Añadir «Usar cuando…» a `retomar-sesion-proyecto` y `descubrir-definir-proyecto`. |
| P1 | Residuos de proveedor | Quitar `model: sonnet` (`consolidar-sesion-proyecto:4`). Eliminar la mención «in this repo» en `playwright:144` y `references/workflows.md:5`. Decidir si los 10 `agents/openai.yaml` se conservan como adaptador opcional o se eliminan. |
| P1 | Geoespacial | Eliminar `## Propósito` y `## USAR CUANDO`, que duplican el `description` (unos 100 tokens por skill). Mover los ejemplos de Chile e incendios a `references/`. Quitar `modelamiento-geoespacial:69`, `preparacion-datos-geoespaciales:86` y `deep-learning-geoespacial:42-43`. En `teledeteccion-optica`, reducir las fórmulas a una tabla. |
| P1 | reverse-engineer-anything | Unir los dos enrutadores en una sola tabla, definir REA en una línea, añadir formato de salida y partir `native-and-artifacts.md`. |
| P2 | playwright | Borrar la instalación duplicada (`:54-59`) y añadir sección de salida. |
| P2 | extraer-base-proyecto | Convertir `:19-20` en listas, quitar la versión del título y añadir sección de salida. |
| P2 | catalogos-stac | Reemplazar `get_items()` por `items()`. |

## Límites

- No se leyó el contenido de `references/` ni de `assets/` (solo su tamaño), así que eficiencia y controles no consideran errores internos de esos archivos.
- Los puntajes son juicio del auditor sobre la rúbrica, no una medición automática.
