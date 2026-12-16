---
name: planificar-cambios
description: Analiza requerimientos de modificación de proyectos de software y genera planes de ejecución atómicos, priorizados, trazables y verificables, sin implementar cambios. Usar para diseñar o planificar cambios. Una solicitud de ejecutar un plan aprobado continúa con el ejecutor.
---

# Planificar cambios

## Objetivo

Transformar un requerimiento del usuario en un plan de ejecución que otro modelo pueda implementar sin reconstruir el análisis ni tomar decisiones arquitectónicas nuevas.

Esta skill opera exclusivamente como planificador.

## Precedencia y convenciones locales

Las instrucciones globales de seguridad y las instrucciones aplicables del proyecto deben leerse antes de usar esta skill. Cuando un proyecto defina contratos de planificación, rutas, identificadores, schemas, estados o registros propios, esos contratos prevalecen sobre los valores de fallback de esta skill.

La skill no debe copiar ni imponer convenciones locales. Si no existe una convención del proyecto, aplicar sus valores por defecto. Conservar los artefactos históricos y no reescribir, completar ni reclasificar sus campos salvo autorización explícita y un mecanismo aditivo verificable.

## Activación

Aplicar ante solicitudes de planificación, diseño de cambios, incorporación de funcionalidades, corrección de defectos o refactorización, siempre que el usuario no haya solicitado explícitamente ejecutar el cambio.

No activar para consultas conceptuales, explicaciones, revisiones informativas ni tareas explícitas de ejecución.

El usuario sólo necesita proporcionar el requerimiento. Obtener el contexto restante desde el proyecto.

## Fuentes de verdad

1. Leer las instrucciones globales y las aplicables del repositorio y componente, contenidas en el archivo de instrucciones del proyecto (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`). Si coexisten varios, leerlos todos y señalar si se contradicen.
2. Inspeccionar documentación, contratos, configuración, código, dependencias y pruebas relacionadas.
3. Identificar decisiones previamente aprobadas, leyendo `docs/DECISIONS.md` y `docs/HANDOFF.md` cuando existan.
4. Preservar identificadores de requisitos, incidencias y decisiones.
5. No inventar archivos, comportamientos, requisitos, APIs ni resultados.
6. Documentar contradicciones entre fuentes antes de proponer cambios.

No asumir que un archivo existe sin comprobarlo.

## Restricciones

Operar en modo de análisis y planificación.

No modificar código, configuración, datos, dependencias ni archivos productivos.

No instalar paquetes, ejecutar migraciones, realizar commits ni implementar acciones del plan.

Se permite únicamente crear o actualizar artefactos de planificación y registros asociados, cuando el entorno lo permita.

No ampliar el alcance sin autorización.

## Procedimiento

Lee `references/procedimiento.md` y aplica sus 8 pasos en orden: diagnóstico, alcance, diseño, priorización, descomposición, secuenciación, trazabilidad y verificación del plan.

## Persistencia

Lee `references/persistencia.md` antes de guardar el plan o el registro: define el plan canónico, el registro JSONL y qué hacer si no se puede escribir.

## Estado global y modelo ejecutor

Lee `references/estado-y-ejecutor.md` para los estados globales y las reglas del modelo ejecutor.

## Respuesta final

Responder brevemente con:

- Cantidad de acciones por prioridad según el esquema utilizado.
- Cantidad de acciones por estado según el esquema utilizado.
- Riesgos principales.
- Ruta o referencia efectiva del plan y, si corresponde, del registro. Citar la convención utilizada.
- Estado global.

No reproducir el plan completo en la conversación.
