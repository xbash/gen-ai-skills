# Reglas específicas — Alternativas, evaluación y decisión

## Alcance

USAR CUANDO: haya que elegir entre opciones de solución, productos, plataformas, proveedores o estrategias (construir, comprar, reutilizar, SaaS).
NO USAR CUANDO: los criterios de decisión no existen todavía; primero `vision_requisitos_negocio_reglas.md`.

## Generar alternativas

- Incluir siempre la opción "no hacer nada" o "mejorar lo existente" como línea base.
- Considerar reutilizar capacidades ya presentes en la organización antes de agregar productos nuevos.
- Presentar entre dos y cuatro alternativas realmente distintas; no variantes cosméticas de la misma.

## Construir, comprar o reutilizar

- Construir cuando la capacidad diferencia al negocio, no existe en el mercado o las restricciones lo exigen; declarar el costo de mantenerla.
- Comprar o SaaS cuando la capacidad es estándar; evaluar dependencia del proveedor, personalización, integración, salida de datos y continuidad del proveedor.
- Reutilizar cuando una plataforma interna cubre la necesidad con ajustes razonables; verificar su capacidad y su dueño.

## Evaluación de proveedores y productos

- Criterios derivados de los atributos de calidad y restricciones, con pesos acordados antes de puntuar.
- Verificar con evidencia: documentación oficial, pruebas de concepto, referencias o respuestas formales. Lo no verificado se marca como tal.
- Revisar licenciamiento, modelo de precios, SLA, soporte local, residencia de datos, seguridad y certificaciones, hoja de ruta y estrategia de salida.
- No afirmar precios, límites ni capacidades de memoria: pedir o citar la fuente con fecha.

## Costo total

- Estimar TCO en un horizonte declarado: licencias o suscripción, infraestructura, implementación, integración, migración, operación, soporte, capacitación y retiro.
- Declarar método, supuestos y rango; separar costos únicos de recurrentes.
- Considerar costo de oportunidad y costo de revertir la decisión.

## Matriz de decisión

- Tabla `Criterio | Peso | Alternativa A | B | C`, con escala explicada y justificación breve por celda relevante.
- Revisar la sensibilidad: si un cambio razonable de pesos invierte el resultado, decirlo.
- La matriz apoya la decisión; los riesgos y criterios eliminatorios se tratan aparte.

## ADR

Registrar cada decisión relevante con: título, estado, contexto, opciones consideradas, decisión, consecuencias (positivas, negativas, riesgos) y condición de revisión. Un ADR por decisión; breve.

## Salida mínima

Alternativas con descripción; tabla comparativa o matriz ponderada; TCO con supuestos; riesgos por alternativa; recomendación justificada; ADR.
