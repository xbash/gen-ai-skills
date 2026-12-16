# Plan revisado: dominio independiente de emprendimiento — 2026-12-08

Sustituye la ubicación inicial dentro de economía y finanzas. La entrevista y la autorización posterior establecieron un dominio separado; ver [análisis](auditoria_economia-finanzas_20261208.md).

| ID | Prioridad | Acción | Dependencia | Aceptación |
| --- | --- | --- | --- | --- |
| EM-01 | P1 | Crear README y skill coordinadora en `skills/emprendimiento/`. | Ninguna | Entrada propia, selección y carga progresiva. |
| EM-02 | P1 | Crear las cinco skills de descubrimiento, corto plazo, mediano plazo, validación y MVP. | Ninguna | Entradas, procedimientos, salidas y límites definidos. |
| EM-03 | P1 | Enlazar el dominio desde el README principal y actualizar la documentación de planificación. | EM-01, EM-02 | Decisiones y rutas coherentes; cambios ajenos preservados. |
| EM-04 | P1 | Validar estructura y ensayar casos sintéticos para cada proceso y la coordinación. | EM-01 a EM-03 | Separar resultados estáticos, funcionales y limitaciones. |

Mantener UTF-8 sin BOM, LF y newline final. No inventar datos ni resultados ni copiar información personal de la conversación. Chile es un contexto inicial configurable; elegir horizonte según oportunidad. Cargar economía y finanzas cuando la tarea lo requiera. Guardar entregables de oportunidad solo a solicitud y sin sobrescribir. La autorización no incluye instalación en perfiles, publicación, contacto con clientes, ventas o desarrollo de productos.

Rollback: retirar archivos nuevos solo si no contienen cambios posteriores; revertir exclusivamente los cambios de esta implementación en los archivos existentes, preservando trabajo previo. No restaurar el árbol completo.

## Resultado de la implementación

- EM-01 a EM-03: implementadas. El README raíz ya tenía cambios preexistentes; solo se agregó la entrada de emprendimiento.
- EM-04, validación estática: formato UTF-8/LF, enlaces locales, frontmatter simple, suma de pesos y `git diff --check` aprobados. El validador oficial no pudo ejecutarse por falta de PyYAML; la revisión de frontmatter no lo sustituye por completo.
- EM-04, simulación manual por el autor, sin sesión independiente ni fuentes externas:
  - Coordinadora: «tengo una idea sin definir» conduce a descubrimiento; no exige recorrer las cinco etapas.
  - Descubrimiento: «servicio para pequeñas empresas» deja cliente y problema indeterminados y prioriza preguntar por el problema; no acredita demanda.
  - Corto plazo: sin datos de precios, clientes o costos, quedan criterios N/D y no se calcula un total completo; la decisión queda condicionada.
  - Mediano plazo: sin evidencia de mercado no se inventa una ponderación ni se recomienda invertir sin condiciones; se deriva a validar.
  - Validación: una hipótesis de pago requiere método, muestra, métrica y umbral previo; no se afirma que exista una venta.
  - MVP: sin evidencia crítica se plantea un servicio manual mínimo y un experimento previo, con inversión condicionada.
- Estas simulaciones revisan la interpretación de las instrucciones por su autor; no acreditan comportamiento de otro agente ni selección automática. Queda pendiente un ensayo independiente o una sesión real de cada skill y la comprobación en otras instalaciones. La implementación documental no demuestra resultados comerciales.
