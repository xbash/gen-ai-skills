# Reglas específicas — Vistas, documentación y transición

## Alcance

USAR CUANDO: haya que comunicar una arquitectura —documento de solución, diagramas, presentación a un comité— o planificar la transición del estado actual al objetivo.
NO USAR CUANDO: el contenido técnico todavía no está decidido; primero los módulos de requisitos, decisión o integración.

## Vistas

- Elegir vistas según la audiencia, no por completitud. Cada diagrama responde a una pregunta concreta.
- Modelo C4 como base: contexto (sistema, usuarios y sistemas externos), contenedores (aplicaciones, almacenes, comunicaciones) y, solo si aporta, componentes. El nivel de código rara vez se documenta.
- Complementar con vistas de 4+1 cuando haga falta: despliegue (infraestructura y ambientes), dinámica (secuencia de un escenario crítico) y datos.
- Cada diagrama lleva título, leyenda, alcance, fecha o versión y notación consistente. Los elementos tienen nombre, tipo y responsabilidad; las flechas, dirección y protocolo o propósito.
- Preferir diagramas como texto versionable (Mermaid, PlantUML, Structurizr DSL) cuando el documento se mantenga en un repositorio.

## Documento de arquitectura de solución

Estructura sugerida (adaptable; arc42 sirve como referencia):

1. Contexto, problema y objetivos.
2. Interesados y sus preocupaciones.
3. Atributos de calidad y restricciones.
4. Alternativas y decisión (con enlace a los ADR).
5. Vistas: contexto, contenedores, despliegue, escenarios críticos.
6. Integración y datos.
7. Seguridad, cumplimiento y privacidad.
8. Operación: observabilidad, continuidad, soporte.
9. Costos estimados con supuestos.
10. Transición y hoja de ruta.
11. Riesgos, deuda técnica aceptada y pendientes.

Omitir secciones que no aportan y decirlo; no rellenar.

## Transición actual → objetivo

- Describir el estado actual con la misma notación que el objetivo para que la diferencia sea visible.
- Dividir la transición en etapas que entreguen valor y sean reversibles cuando sea posible (p. ej., coexistencia, strangler, migración por lotes).
- Por etapa: alcance, dependencias, migración de datos, convivencia de sistemas, criterio de salida y plan de reversa.
- Identificar el retiro de componentes antiguos; una transición sin retiro acumula costo.

## Marcos de referencia

- TOGAF, Well-Architected de los proveedores cloud, ISO/IEC 25010 o marcos internos sirven como listas de verificación, no como plantilla obligatoria.
- Citar el marco y su versión solo si se usó realmente; no afirmar cumplimiento sin evaluación.

## Salida mínima

Vistas pertinentes con leyenda; documento de solución con secciones aplicables; hoja de ruta por etapas con criterios de salida y reversa.
