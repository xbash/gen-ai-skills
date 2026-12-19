# Reglas específicas — Visión, negocio y requisitos de la solución

## Alcance

USAR CUANDO: haya que entender una iniciativa, fijar el alcance de una solución o definir los criterios con que se evaluará.
NO USAR CUANDO: los requisitos ya están aprobados y la tarea es elegir entre opciones (`alternativas_decision_reglas.md`).

## Problema y objetivos

- Formular el problema en términos de negocio antes que de tecnología: qué falla, para quién y con qué costo u oportunidad.
- Definir objetivos medibles y el indicador con que se sabrá si la solución funcionó. Si no hay línea base, declararlo.
- Separar necesidad, solución pedida y solución supuesta: una solicitud de "un sistema X" puede no ser la mejor respuesta.

## Interesados

- Identificar patrocinador, usuarios, operación, seguridad, cumplimiento, finanzas, proveedores y equipos de sistemas vecinos.
- Registrar para cada uno su interés, su poder de decisión y la preocupación que la arquitectura debe atender.
- Señalar conflictos entre interesados y quién los resuelve.

## Atributos de calidad

- Expresar cada atributo como escenario verificable: estímulo, entorno, respuesta y medida (p. ej., "con 500 usuarios concurrentes, el 95 % de las consultas responde en menos de 2 s").
- Cubrir al menos los pertinentes: disponibilidad, rendimiento, escalabilidad, seguridad, privacidad, mantenibilidad, operabilidad, portabilidad, costo y cumplimiento. ISO/IEC 25010 sirve como lista de referencia.
- Priorizar: no todos los atributos pesan igual; los conflictos entre ellos (costo vs. disponibilidad, seguridad vs. usabilidad) se resuelven explícitamente.
- Marcar como supuesto cualquier volumen, crecimiento o SLA no confirmado.

## Restricciones y supuestos

- Restricciones: tecnologías o proveedores obligatorios, contratos vigentes, normativa (p. ej., protección de datos personales, regulación sectorial), residencia de datos, presupuesto, plazos, habilidades del equipo y políticas corporativas.
- Supuestos: numerados, con responsable de validarlos y efecto si resultan falsos.

## Alcance

- Declarar qué entra, qué queda fuera y qué se difiere.
- Identificar sistemas existentes afectados y dependencias externas.
- Definir criterios de aceptación de la solución, trazables a objetivos y atributos de calidad.

## Salida mínima

Problema y objetivos; tabla de interesados; escenarios de atributos de calidad priorizados; restricciones; supuestos numerados; alcance dentro/fuera; criterios de aceptación; preguntas abiertas.
