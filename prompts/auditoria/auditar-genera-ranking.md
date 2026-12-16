# Tarea: Auditoría y ranking de skills de `gen-ai-skills`

## Contexto
- Proyecto: `C:\rutinas-local\gen-ai-skills-root\gen-ai-skills`
- Los skills se crearon entre 2025 y 2026 con ayuda de modelos de OpenAI. Muchos no se han revisado desde entonces.
- Objetivo: que cada skill funcione igual en cualquier modelo (Claude, GPT, Gemini, modelos locales) y que gaste pocos tokens.

## Alcance
- Incluye cada skill del proyecto: su `SKILL.md` (o equivalente), sus referencias, scripts y plantillas.
- Excluye `respaldo/` y las copias archivadas, salvo que te pida compararlas.
- **Solo lectura:** no modifiques, muevas ni borres archivos.

## Criterios de evaluación (puntaje de 0 a 5 cada uno)
1. **Disparo (trigger):** el `description` dice con claridad cuándo usar el skill y cuándo no, sin solaparse con otros skills.
2. **Estructura y redacción:** orden lógico, instrucciones en imperativo, sin ambigüedad, relleno ni repeticiones.
3. **Reglas y restricciones:** son explícitas, verificables y no se contradicen.
4. **Controles de calidad:** definen criterios de salida, validaciones, manejo de errores y casos borde, y dicen qué hacer ante falta de información.
5. **Portabilidad entre modelos:** no dependen de herramientas, sintaxis o comportamientos propios de un proveedor (por ejemplo, nombres de tools de Codex/OpenAI o formatos exclusivos de GPT).
6. **Eficiencia de tokens:** tamaño razonable, carga progresiva (referencias que se leen solo cuando hacen falta) y nada de texto que el modelo ya sabe.
7. **Formato de salida:** el resultado esperado es concreto y consistente.

Puntaje total = promedio ponderado. Pesos: portabilidad ×1.5 y eficiencia ×1.5; los demás criterios ×1. Indica el tamaño aproximado de cada skill en tokens.

## Proceso
1. Lista todos los skills con su ruta.
2. Evalúa cada skill con la rúbrica. Respalda cada puntaje bajo (≤2) con evidencia en formato `archivo:línea`.
3. Detecta problemas que cruzan varios skills: duplicados, solapamiento de triggers y patrones heredados de OpenAI que se repiten.

## Entregable
1. **Tabla de ranking**, de mejor a peor, con estas columnas: posición, skill, puntaje por criterio, total, tokens aprox., veredicto en una línea.
2. **Top 3 y bottom 3:** qué hace bien o mal cada uno, con evidencia.
3. **Hallazgos transversales:** máximo 5 viñetas.
4. **Plan de mejora priorizado:** qué skills corregir primero y el cambio concreto para cada uno (sin aplicarlo).

Sé conciso: no repitas el contenido de los skills, cítalo.