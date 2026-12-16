# Contenido de cada artefacto


### `docs/CONTEXT.md` — qué es el proyecto y en qué punto está

- Objetivo, alcance y componentes vigentes; estructura relevante del proyecto.
- Estado técnico actual: qué existe y funciona, con la evidencia que lo respalda (archivos, pruebas, resultados).
- Límites y restricciones permanentes que condicionan el trabajo.
- Fecha de corte (fecha de la consolidación) y, si hay Git, el commit o estado del árbol al que corresponde.
- No contiene tareas pendientes ni historial de la sesión.

### `docs/DECISIONS.md` — qué quedó decidido

- Una entrada por decisión, con identificador estable y correlativo (sin reutilizar ni renumerar), estado (por ejemplo, aprobada, propuesta, reemplazada), fecha, quién la aprobó, motivo y alcance.
- Sólo se registran decisiones **aprobadas por quien corresponde**. Mantener las propuestas pendientes de aprobación separadas de las decisiones vigentes.
- Una decisión que reemplaza a otra la referencia y marca a la anterior como reemplazada, sin borrarla.
- No se registran detalles de implementación que el código o los documentos ya reflejan.

### `docs/HANDOFF.md` — cómo retomar

- Fecha de corte y, si hay Git, el commit o estado del árbol al cierre; permite a quien retoma detectar si el documento quedó desactualizado.
- Estado verificable al cierre: último hito alcanzado y la evidencia que lo sustenta.
- Ruta de lectura mínima para retomar (qué documentos leer y en qué orden).
- Próxima acción: una lista corta, priorizada y ejecutable, con dependencias y criterio de cierre cuando existan.
- Riesgos, bloqueos y discrepancias abiertas; qué falta verificar. Enlazar el registro de riesgos vigente (`RISK.md`, `RISKS.md` o equivalente local). Si coexisten, comprobar alcance y autoridad. Si persiste la ambigüedad, citar ambas rutas como pendiente.
- Pendientes de decisión de quien dirige el proyecto, separados de las tareas de ejecución.
- Debe poder leerse sola: quien retoma no necesita la conversación anterior.
