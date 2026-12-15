---
name: consolidar-sesion-proyecto
description: "Consolida el estado operativo de una sesión de trabajo en docs/CONTEXT.md, docs/DECISIONS.md y docs/HANDOFF.md para permitir continuidad posterior sin depender de la conversación previa. Usar para el cierre o transferencia de una sesión, o cuando se solicite registrar una decisión aprobada durante la sesión."
model: sonnet
---

# Consolidar sesión de proyecto

## Selección de modalidad

**PUNTUAL**. Cuando se pida registrar una decisión durante la sesión, leer las instrucciones locales y el registro de decisiones vigente. Confirmar que la aprobación, su alcance y su autoría están respaldados por evidencia. Si son ambiguos, presentar el texto candidato y pedir la aclaración indispensable antes de escribir.

1. Comprobar si la decisión ya está registrada. Si coincide, devolver su identificador. Si reemplaza una decisión, conservar la anterior y enlazarlas según la convención local.
2. Actualizar exclusivamente el registro de decisiones (`docs/DECISIONS.md` por defecto). Conservar formato e identificadores, motivo, alcance, fecha y referencia a la aprobación. Crear solo ese registro si corresponde.
3. Verificar la entrada y comunicar ruta, identificador y resultado. El corte de continuidad permanece en su fecha previa. Aquí termina PUNTUAL.

**COMPLETA**. Aplicar el procedimiento siguiente cuando se solicite consolidar la sesión, pausarla para transferencia o preparar su cierre. Una entrevista o una propuesta aislada no activa la escritura.

## Objetivo

Consolidar el estado operativo vigente del proyecto antes de interrumpir, reiniciar, transferir o cerrar una sesión de trabajo.

La consolidación debe permitir que una nueva sesión, agente o modelo pueda continuar correctamente sin depender de la conversación anterior y sin reconstruir contexto mediante suposiciones.

Esta skill puede utilizarse cuando:

- el contexto o los tokens disponibles estén próximos a agotarse;
- se vaya a iniciar una nueva sesión;
- se cambie de agente o modelo;
- se transfiera el trabajo a otro entorno;
- se realice una pausa;
- se cierre el editor, el agente, las terminales o el navegador;
- finalice la jornada de trabajo.

El resultado debe ser el mismo independientemente de cuánto tiempo transcurra antes de retomar el proyecto.

## Principios

1. Priorizar continuidad operativa por sobre historia de la sesión.
2. Registrar únicamente información que afecte trabajo futuro.
3. Basarse en evidencia verificable del proyecto y de la sesión.
4. No reconstruir hechos desde memoria si existe evidencia local.
5. Mantener un único estado canónico y vigente.
6. Eliminar redundancias y contenido obsoleto.
7. No crear archivos auxiliares, históricos o temporales innecesarios.
8. Los artefactos de continuidad representan estado, no una bitácora histórica.

## Artefactos obligatorios

La modalidad COMPLETA debe crear o actualizar exclusivamente los siguientes artefactos de continuidad:

```text
docs/
├── CONTEXT.md
├── DECISIONS.md
└── HANDOFF.md
```

Los artefactos se crean si faltan y se actualizan si existen. No se crean otros archivos (resúmenes, bitácoras, copias, notas temporales).

## Contenido de cada artefacto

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

## Procedimiento

1. **Ubicar el proyecto.** Determinar la raíz, leer las instrucciones vigentes del proyecto (por ejemplo `AGENTS.md` y los archivos de instrucciones propios de cada herramienta) y los tres artefactos actuales, si existen.
2. **Reunir y clasificar evidencia.** Usar `git log` y `git diff --stat` desde el commit de corte del handoff, y lo ya visto en la sesión; no releer archivos ya leídos ni correr pruebas si no hubo cambios de código. Clasificar en: decisión aprobada, propuesta sin aprobar, cambio realizado, resultado verificado y afirmación no verificada. Sólo lo que afecta el trabajo futuro pasa a los artefactos.
3. **Actualizar los tres artefactos** con las reglas de la sección siguiente, editando solo las secciones afectadas y comprobando que cifras y referencias coincidan entre ellos.
4. **Rectores afectados.** Si en la sesión ya se ejecutó `alinear-rectores-proyecto`, omitir este paso. Si no, anotar en «Salida» los rectores que la sesión pudo dejar desactualizados, sin buscarlos exhaustivamente.
5. **Informar** con el formato de la sección «Salida».

## Reglas de edición

- Un solo estado vigente: se **reemplaza** lo obsoleto, no se acumula «actualización del día X» encima de lo anterior.
- Lo que se resuelve sale de «pendientes»; lo que deja de ser cierto se corrige o se elimina.
- Lo que no se puede comprobar se rotula «no verificado» o «por confirmar»; no se completa con suposiciones.
- Cada cifra o afirmación de estado cita, cuando es posible, el archivo o la ejecución que la respalda.
- Se conservan los identificadores existentes (decisiones, tareas, riesgos) tal como figuran en el proyecto.
- Se respeta el formato y el estilo de los artefactos existentes; se modifican sólo las secciones afectadas.
- Se distingue lo confirmado de lo simulado, provisional o propuesto.
- No se registran secretos, credenciales, datos personales ni textos extensos copiados de documentos.

## Restricciones

- Si el proyecto tiene componentes con documentación propia (por ejemplo, una carpeta por fase), esta skill consolida solo los artefactos de la raíz; los demás rectores se alinean con `alinear-rectores-proyecto`.
- Se escriben **solamente** `docs/CONTEXT.md`, `docs/DECISIONS.md` y `docs/HANDOFF.md`. Los demás archivos rectores (`README.md`, `AGENTS.md`, `VERSION`, `CHANGELOG.md`, `docs/EVALUATION.md`, `docs/DATA.md`, `docs/MODEL.md`, `docs/RISKS.md`, entre otros) no se modifican: su actualización requiere autorización propia.
- No se implementan cambios del proyecto durante la consolidación (código, datos, configuración).
- No se hacen commits, envíos ni borrados; no se instalan paquetes.
- No se presenta como hecho lo que no se verificó, ni como decisión lo que no se aprobó.
- Si una instrucción del proyecto contradice esta skill, prevalece la del proyecto y la contradicción se declara.
- Si falta un artefacto en `docs/`, se crea; si el proyecto usa otra ubicación para ellos, se usa esa y se indica.

## Salida

Responder, en español y de forma breve, con:

1. Archivos actualizados y un resumen de qué cambió en cada uno.
2. Verificaciones realizadas y su resultado (pruebas, lectura de archivos); lo que no se pudo verificar y las discrepancias encontradas.
3. Estado resultante en una línea y la próxima acción recomendada.
4. Pendientes de decisión de quien dirige el proyecto y, si los hay, rectores posiblemente desactualizados con la recomendación de ejecutar `alinear-rectores-proyecto`.

## Criterio de finalización

La consolidación está completa cuando una sesión nueva, sin acceso a esta conversación, puede leer los tres artefactos y saber qué se está construyendo, qué está verificado, qué decisiones obligan, qué está pendiente y cuál es el siguiente paso, sin reconstruir nada por suposición; y cuando no queda contenido obsoleto, duplicado ni archivos residuales.
