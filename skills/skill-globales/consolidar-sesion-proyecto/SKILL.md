---
name: consolidar-sesion-proyecto
description: "Consolida el estado operativo de una sesión de trabajo en docs/CONTEXT.md, docs/DECISIONS.md y docs/HANDOFF.md para permitir continuidad posterior sin depender de la conversación previa. Usar para el cierre o transferencia de una sesión, o cuando se solicite registrar una decisión aprobada durante la sesión."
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

## Principios y reglas de edición

Antes de editar los tres artefactos, lee `references/principios-y-reglas.md`.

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

Para saber qué debe contener cada artefacto, lee `assets/contenido-artefactos.md`.

## Procedimiento

1. **Ubicar el proyecto.** Determinar la raíz. No releer instrucciones del proyecto ya cargadas en el contexto. Leer completo `HANDOFF.md`. De `CONTEXT.md` y `DECISIONS.md`, listar primero los encabezados (`grep -n '^#'`) y leer solo las secciones afectadas por la sesión; en `DECISIONS.md`, siempre las propuestas pendientes y el último identificador. Si existe el tablero (`docs/seguimiento/BOARD.md` o, si no, `docs/BOARD.md`), leerlo completo.
2. **Reunir y clasificar evidencia.** Usar `git log` y `git diff --stat` desde el commit de corte del handoff, y lo ya visto en la sesión; no releer archivos ya leídos ni correr pruebas si no hubo cambios de código. Clasificar en: decisión aprobada, propuesta sin aprobar, cambio realizado, resultado verificado y afirmación no verificada. Sólo lo que afecta el trabajo futuro pasa a los artefactos.
   Si hay tablero, contrastar sus tareas con los archivos y trasladarlas así:
   - Terminadas: cuentan como resultado verificado solo si su evidencia se comprueba.
   - En curso, por hacer y bloqueadas: a las próximas acciones o a los bloqueos de `HANDOFF.md`, con su identificador, su criterio de cierre y el objetivo del ciclo.
   - Bandeja: no se copia; `HANDOFF.md` indica que hay ideas en espera y remite al tablero.
3. **Actualizar los tres artefactos** con las reglas de la sección siguiente, editando solo las secciones afectadas y comprobando que cifras y referencias coincidan entre ellos.
4. **Rectores afectados.** Si en la sesión ya se ejecutó `alinear-rectores-proyecto`, omitir este paso. Si no, anotar en «Salida» los rectores que la sesión pudo dejar desactualizados, sin buscarlos exhaustivamente.
5. **Informar** con el formato de la sección «Salida».

## Restricciones

- Si el proyecto tiene componentes con documentación propia (por ejemplo, una carpeta por fase), esta skill consolida solo los artefactos de la raíz; los demás rectores se alinean con `alinear-rectores-proyecto`.
- Se escriben **solamente** `docs/CONTEXT.md`, `docs/DECISIONS.md` y `docs/HANDOFF.md`. Los demás archivos rectores (`README.md`, `AGENTS.md`, `VERSION`, `CHANGELOG.md`, `docs/EVALUATION.md`, `docs/DATA.md`, `docs/MODEL.md`, `docs/RISKS.md`, entre otros) no se modifican: su actualización requiere autorización propia.
- El tablero (`docs/seguimiento/BOARD.md` o `docs/BOARD.md`) se lee, pero no se modifica ni se crea: lo actualiza `enfocar-tareas-proyecto`. Si quedó desactualizado, declararlo en «Salida».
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
