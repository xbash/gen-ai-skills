# Diseño: dominio `skills/oracle-dba-admin`

Estado: aprobado el 2026-12-24 (SG-28).

## Intención

Que un asistente de IA ayude a operar y diagnosticar bases Oracle 19c en producción, con conocimiento trazable a la documentación oficial.

## Objetivos, no objetivos y antiobjetivos

- Objetivo: ocho áreas, cada una cargable por separado.
- No objetivo: preparar certificaciones, resumir los libros, cubrir 12c, 21c o posteriores, ni Seguridad como área propia.
- Antiobjetivo: que proponga un cambio destructivo sin advertencia ni rollback, que invente sintaxis o que induzca a usar opciones sin licencia.

## Restricciones

- Repositorio con remoto en GitHub: redacción propia, sin copiar texto ni figuras; los PDF quedan fuera del repositorio.
- UTF-8 sin BOM, LF, convenciones de `AGENTS.md`.
- Los parches y bugs específicos requieren My Oracle Support y quedan fuera.

## Enfoques considerados

| Enfoque | A cambio |
|---|---|
| Documentación 19c con los índices de los cursos como mapa | Los laboratorios quedan fuera |
| Solo documentación 19c | Más simple; los temas salen de los problemas de producción |
| Cursos validados contra 19c | Lo más caro y con mayor riesgo de derechos |

Elegido por el usuario: libros oficiales 19c descargados, para las ocho áreas. Los índices de los cursos se usan solo para comprobar cobertura.

## Fuentes

`<ruta-local>\oracle-19c-docs\`, una carpeta por área.

## Estructura

| Archivo | Contenido | Libros de origen |
|---|---|---|
| `README.md` | Router: qué módulo cargar según la tarea o el síntoma | |
| `instrucciones_base_oracle.md` | Reglas de producción: identificar versión, rol, CDB/PDB y RAC antes de actuar; diagnóstico de solo lectura primero; confirmación y rollback; licencias | |
| `instalacion_actualizacion_reglas.md` | Instalación y actualización | Instalación Linux, Grid Infrastructure, Upgrade |
| `administracion_reglas.md` | Administración | Administrator's Guide |
| `respaldo_recuperacion_reglas.md` | Respaldo y recuperación | Backup and Recovery |
| `multitenant_reglas.md` | Arquitectura multitenant | Multitenant |
| `asm_reglas.md` | Administración de ASM | ASM |
| `rendimiento_reglas.md` | Gestión y ajuste del rendimiento | Performance Tuning, SQL Tuning |
| `data_guard_reglas.md` | Administración de Data Guard | Concepts, Broker |
| `rac_reglas.md` | Administración de RAC | RAC, Clusterware |
| `checklist_cambio_oracle.md` | Cierre de cambios en producción | |

Fuera del dominio: una línea en `README.md` del repositorio y una remisión en `skills/operaciones-tecnologia/bases_datos_operacion_reglas.md`.

## Forma de cada módulo

- Alcance y cuándo cargarlo.
- Entradas por síntoma o tarea: diagnóstico (solo lectura), interpretación, acción, verificación, rollback.
- Marca de licencia cuando aplique (Diagnostics Pack, Tuning Pack, Active Data Guard, RAC, Multitenant).
- Referencia a libro y capítulo, con la edición usada.
- Límite orientativo: 300 líneas por módulo.

## Criterios de aceptación

- Cada vista, paquete y comando citado aparece en los libros de origen (comprobación por búsqueda en el texto).
- Toda acción que modifica estado tiene advertencia y rollback, o declara que no lo hay.
- Los enlaces internos resuelven y el router cubre los ocho módulos.
- Revisión por un agente distinto del que redactó.
- Ningún párrafo copiado de los libros.

## A criterio de quien implemente

Elección de síntomas y tareas dentro de cada área, guiada por los índices de libros y cursos. Se asume Linux como plataforma.
