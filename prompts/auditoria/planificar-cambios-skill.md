/planificar-cambios

# Objetivo
Planificar la corrección de todos los hallazgos de la auditoría de skills de `C:\rutinas-local\gen-ai-skills-root\gen-ai-skills`. Solo planificas: no modifiques, muevas ni borres archivos.

# Entrada
Hallazgos y plan de mejora de la auditoría anterior (31 skills evaluados):
1. Agregar frontmatter (`name`, `description`) a los 8 skills de `skills/geoespacial/*`. Pasar "USAR CUANDO" al `description` y recortar "Conceptos clave" a una referencia opcional.
2. Elegir una fuente única de verdad para los skills. Generar las copias `.agents/`, `.claude/` y `.gemini/` desde ella. Resolver los duplicados: `auditar-contratos-proyecto` (2 rutas), `playwright` (`examples/`) y `precheck-publica-repo` (2 carpetas).
3. Separar lo específico de proveedor:
   - `grill-me`: sacar el bloque "Codex adaptations" (líneas 11-32) a `references/codex.md` y reemplazar `request_user_input` por texto agnóstico.
   - `playwright`: sacar las líneas 37-41 (`$CODEX_HOME`).
   - Skills que citan `AGENTS.md` (`precheck-publica-repo:21`, `retomar-sesion-proyecto:21,74`, `planificar-cambios:30`): reemplazar por "archivo de instrucciones del proyecto (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`)".
4. Partir `reverse-engineer-anything` (506 líneas): `SKILL.md` de menos de 150 líneas con el enrutador y el resto en `references/`. Quitar `version` y `tool_count` del frontmatter.
5. Acortar `planificar-cambios` y `consolidar-sesion-proyecto` a menos de 80 líneas, moviendo las plantillas a `assets/`.
6. Definir formato de salida (plantilla de 5 a 8 líneas) en los skills de `emprendimiento/*`.
7. `find-skills`: dejar solo el flujo y el caso sin resultados.

# Decisiones previas (no las reabras)
- Ejecutor: Haiku 5.5. Debe ejecutar sin pensar ni decidir.
- Antes de planificar, comprueba el estado real de cada archivo. Las líneas citadas pueden haber cambiado.
- Si un hallazgo exige una decisión de diseño (por ejemplo, cuál es la fuente única del punto 2), resuélvela tú en el plan y déjala fijada como dato, sin alternativas.

# Requisitos del plan
1. **Pasos atómicos y ordenados.** Un paso, un archivo o una operación. Primero los que no tienen dependencias, y el punto 2 antes del 3 para no editar copias que luego se regenerarán.
2. **Cero juicio para el ejecutor.** Cada paso incluye:
   - Ruta absoluta.
   - Operación exacta: crear, reemplazar o mover.
   - Texto literal a insertar, o par `old_text` → `new_text` con un fragmento único.
   - Para mover: origen y destino completos.
   - Criterio de verificación mecánico: un comando con su salida esperada (`grep`, conteo de líneas, existencia de archivo).
3. **Contenido ya redactado.** Todo texto nuevo (frontmatter, `description`, plantillas de salida, textos agnósticos) va escrito completo en el plan. El ejecutor no redacta nada.
4. **Eficiencia de tokens para Haiku.**
   - Indica en cada paso qué herramienta usar: `Edit` para cambios puntuales, `Bash` para mover o copiar.
   - Prohíbe releer archivos ya editados y prohíbe explorar.
   - Los pasos no deben requerir leer más del fragmento citado.
   - Agrupa en un solo paso las operaciones idénticas sobre varios archivos (por ejemplo, un script para los 8 de geoespacial).
5. **Reglas de parada.** El ejecutor se detiene y reporta, sin improvisar, si:
   - `old_text` no existe o aparece más de una vez.
   - La verificación de un paso no da la salida esperada.
   - La ruta no existe.
6. **Seguridad.**
   - Antes de cualquier borrado o movimiento masivo, un paso de respaldo a `C:\rutinas-local\gen-ai-skills-root\respaldo\<fecha>\`.
   - Ningún paso borra sin un respaldo previo verificado.
   - No hay commits ni push.
7. **Cierre.** Un paso final de verificación global: todos los `SKILL.md` tienen frontmatter, no queda `request_user_input` ni `CODEX_HOME` en el cuerpo, ningún `SKILL.md` supera su límite de líneas.

# Entregable
- Un solo archivo de plan: `docs/plans/PLAN_actualizacion_skills.md`.
- Una tabla de trazabilidad hallazgo → pasos del plan.
- Una sección corta "Instrucciones para el ejecutor" al inicio, con las reglas 4 y 5 en un máximo de 10 líneas.
- Al final, dime cuántos pasos tiene el plan y qué decisiones de diseño dejaste fijadas.