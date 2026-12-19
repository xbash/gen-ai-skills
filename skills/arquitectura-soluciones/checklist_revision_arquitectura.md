# Checklist — Revisión de una propuesta de arquitectura de solución

Usar este checklist al revisar o cerrar una propuesta. Marcar lo no aplicable como `N/A` con motivo.

## Negocio y alcance

- [ ] El problema y los objetivos están formulados en términos de negocio y son medibles.
- [ ] Los interesados y sus preocupaciones están identificados.
- [ ] El alcance declara qué entra, qué queda fuera y qué se difiere.
- [ ] Los criterios de aceptación son trazables a objetivos y atributos de calidad.

## Atributos de calidad y restricciones

- [ ] Los atributos de calidad críticos están expresados como escenarios verificables y priorizados.
- [ ] Las restricciones (normativa, contratos, presupuesto, plazos, tecnología obligatoria) están declaradas.
- [ ] Los supuestos están numerados, con responsable y efecto si fallan.

## Decisión

- [ ] Se consideraron alternativas reales, incluida la línea base.
- [ ] Los criterios y pesos se fijaron antes de puntuar.
- [ ] Precios, capacidades y SLA citados tienen fuente y fecha, o están marcados como no verificados.
- [ ] El TCO declara horizonte, método y supuestos.
- [ ] Las decisiones relevantes tienen ADR.
- [ ] La solución no agrega complejidad que los requisitos no justifican.

## Integración y datos

- [ ] Cada entidad de negocio tiene un sistema de registro.
- [ ] Cada integración tiene patrón, contrato, dueño y manejo de fallas.
- [ ] La consistencia requerida por flujo está declarada.
- [ ] Los datos personales o regulados tienen clasificación, protección, retención y residencia definidas.

## Seguridad y operación

- [ ] Autenticación, autorización, secretos y exposición de red están considerados.
- [ ] Hay observabilidad suficiente para operar y diagnosticar.
- [ ] Disponibilidad, respaldo, RPO/RTO y continuidad están alineados con los atributos de calidad.
- [ ] Están identificados quién opera y quién da soporte a cada componente.

## Documentación y transición

- [ ] Las vistas responden a preguntas de la audiencia y tienen leyenda.
- [ ] La transición está dividida en etapas con criterio de salida y reversa.
- [ ] El retiro de componentes antiguos está planificado.
- [ ] Riesgos, deuda técnica aceptada y pendientes están registrados con responsable.

## Puerta de control

- [ ] Resultado declarado: `APROBADO`, `CONDICIONADO` (con condiciones) o `BLOQUEADO` (con causa), con justificación verificable. La IA recomienda; aprueba el responsable humano.
