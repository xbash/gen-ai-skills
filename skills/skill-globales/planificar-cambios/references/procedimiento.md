# Procedimiento de planificación

### 1. Diagnóstico

Determinar:
- Estado actual verificable.
- Estado objetivo solicitado.
- Brecha entre ambos estados.
- Archivos, módulos y componentes afectados.
- Contratos e interfaces que deben preservarse.
- Pruebas y validaciones existentes.
- Dependencias, riesgos y restricciones.
- Decisiones pendientes.

Distinguir hechos verificados, supuestos y limitaciones.

### 2. Alcance

Definir expresamente:
- Dentro de alcance: cambios necesarios para satisfacer el requerimiento.
- Fuera de alcance: mejoras identificadas pero no necesarias.

No incorporar refactorizaciones generales no solicitadas.

### 3. Diseño

Definir una solución concreta, compatible con la arquitectura vigente.

Reutilizar decisiones existentes y evitar introducir dependencias innecesarias.

Si falta una decisión imprescindible, registrarla como pendiente. No resolverla arbitrariamente.

### 4. Priorización

Clasificar las acciones:

- P0: bloqueante o crítico para una implementación correcta, segura o reproducible.
- P1: necesario dentro del cambio solicitado.
- P2: mejora diferible.

La prioridad no sustituye el orden de dependencias.

### 5. Descomposición

Generar acciones atómicas con los identificadores definidos por la convención aplicable; usar `P01`, `P02`, `P03`, etc. sólo como ejemplo cuando no exista una convención local.

Usar el esquema local. Como formato por defecto, cada acción debe contener:

- Identificador y nombre.
- Prioridad: P0, P1 o P2.
- Estado: READY, BLOCKED o REQUIRES_CONFIRMATION.
- Objetivo.
- Justificación.
- Archivos o rutas afectadas.
- Cambio concreto que debe realizarse.
- Dependencias entre acciones.
- Precondiciones.
- Validación mediante comandos, pruebas o inspecciones.
- Criterio objetivo de aceptación.
- Riesgos u observaciones relevantes.

Una acción READY debe poder ejecutarse sin decisiones de diseño adicionales.

Evitar acciones genéricas como "mejorar código", "refactorizar" o "corregir problemas" sin especificaciones verificables.

### 6. Secuenciación

Ordenar las acciones respetando dependencias y prioridades.

Identificar acciones independientes que puedan ejecutarse por separado.

No marcar READY una acción que tenga precondiciones incumplidas o decisiones abiertas.

### 7. Trazabilidad

Relacionar, cuando exista evidencia:

Requerimiento → decisión → acción → archivo → validación → criterio de aceptación.

Conservar identificadores existentes de RF, RNF, incidencias y decisiones.

### 8. Verificación del plan

Antes de finalizar, comprobar:

- Objetivo y alcance definidos.
- Estado actual inspeccionado.
- Archivos afectados identificados.
- Acciones suficientemente pequeñas.
- Prioridades y dependencias coherentes.
- Validaciones y criterios de aceptación objetivos.
- Decisiones abiertas identificadas.
- Ausencia de modificaciones fuera de alcance.
- Posibilidad de ejecutar cada acción READY sin reinterpretar el diseño.

Si una acción no cumple, refinarla o bloquearla.
