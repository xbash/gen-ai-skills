# Reglas específicas — Integración de sistemas y flujos de datos

## Alcance

USAR CUANDO: la solución conecte sistemas, intercambie o sincronice datos, o dependa de servicios internos o externos.
NO USAR CUANDO: la tarea sea el diseño interno de una API o de un módulo (`skills/ingenieria-software/backend_api_reglas.md` o `diseno_arquitectura_reglas.md`).

## Paisaje de sistemas

- Inventariar los sistemas involucrados: dueño, función, datos que gobierna, interfaces disponibles, tecnología y restricciones.
- Identificar el sistema de registro (fuente de verdad) de cada entidad de negocio.
- Dibujar el contexto: la solución, los actores y los sistemas con los que intercambia, con dirección y tipo de cada flujo.

## Patrones de integración

Elegir según el requisito, no por preferencia:

| Patrón | Adecuado cuando | Cuidar |
| --- | --- | --- |
| API síncrona (REST, gRPC) | Se necesita respuesta inmediata y el proveedor está disponible | Acoplamiento temporal, timeouts, reintentos, límites de tasa |
| Mensajería o eventos | Desacoplar productores y consumidores, tolerar indisponibilidad | Orden, duplicados, idempotencia, esquema de eventos, reprocesamiento |
| Transferencia por lotes o archivos | Grandes volúmenes sin requisito de inmediatez | Ventanas, validación, reintentos, conciliación |
| ETL/ELT o CDC | Poblar analítica o replicar cambios | Latencia, calidad de datos, impacto en la fuente |
| Integración vía plataforma (iPaaS, ESB, API gateway) | Muchas integraciones con políticas comunes | Punto único de falla, dependencia del producto, costo |

## Contratos

- Por cada integración: formato, esquema, semántica, errores, idempotencia, seguridad, SLA, volumen y versionado.
- Preferir contratos versionados y compatibilidad hacia atrás; definir cómo se deprecan versiones.
- Declarar quién es dueño del contrato y cómo se notifica un cambio.

## Datos y consistencia

- Definir qué consistencia necesita cada flujo (fuerte o eventual) y qué ocurre en la ventana de inconsistencia.
- Tratar datos maestros y referencias compartidas: dueño, calidad, sincronización y resolución de conflictos.
- Clasificar los datos (personales, sensibles, regulados) y aplicar cifrado, minimización, retención y residencia según corresponda.
- Considerar conciliación y trazabilidad de extremo a extremo.

## Fallas y operación

- Para cada dependencia: comportamiento ante caída, lentitud o respuesta inválida (reintentos con backoff, circuit breaker, cola, degradación).
- Observabilidad de la integración: correlación de solicitudes, métricas de volumen, error y latencia, alertas.
- Seguridad: autenticación entre sistemas, mínimo privilegio, gestión de secretos y exposición de red.

## Salida mínima

Diagrama de contexto; tabla de integraciones `Origen | Destino | Patrón | Datos | Frecuencia/volumen | Contrato | Manejo de fallas`; sistema de registro por entidad; riesgos de consistencia y seguridad.
