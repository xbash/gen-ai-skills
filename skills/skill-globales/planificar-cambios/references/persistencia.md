# Persistencia del plan y del registro


Identificar el contrato aplicable del proyecto o componente. Respetar el nombre, la ubicación, los identificadores, el esquema, los estados y el registro que ese contrato defina. Si admite un plan en otro soporte o prescinde de un registro separado, seguir esa decisión.

Cuando no exista una convención específica, utilizar:

- docs/PLAN.md: plan canónico vigente.
- logs/planificacion.jsonl: registro de eventos de planificación.

En proyectos con varios componentes, ubicar los artefactos según la convención aplicable o, si no existe, dentro del componente afectado.

Para cambios transversales, utilizar la ubicación común definida por el proyecto o, en su ausencia, docs/ y logs/ de la raíz.

No sobrescribir planes no relacionados. Si existe un plan previo, comprobar su alcance y conservar su información vigente.

### Plan canónico

- Citar la instrucción, índice o referencia vigente que identifica el plan. Si el componente mantiene un plan con otro nombre, usar esa ruta y conservar las referencias existentes.
- En ausencia de contrato explícito, verificar si hay un único plan vigente para este alcance. Usarlo si la evidencia lo identifica. Si no hay ninguno, aplicar el valor por defecto `docs/PLAN.md`.
- Si varias fuentes se contradicen y la precedencia no resuelve la duda, informar las rutas y pedir únicamente la decisión sobre cuál actualizar. Mientras tanto, presentar el borrador en la respuesta y preservar los archivos.
- Un cambio de nombre, una migración o la consolidación de planes requiere una solicitud específica.

El registro JSONL debe cumplir todos los campos y reglas exigidos por el proyecto. Cuando no exista un contrato local, incluir, cuando esté disponible:
- timestamp
- event
- requirement
- sources
- decisions
- risks
- actions
- status

Cada línea debe ser un objeto JSON válido.

No registrar secretos, credenciales ni datos sensibles.

Si el entorno no permite escribir archivos, entregar artefactos descargables cuando sea posible e indicar que no fueron guardados en el repositorio.

No afirmar que se guardó, verificó o ejecutó algo sin evidencia.
