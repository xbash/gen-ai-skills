# Dominio: Academia

Organizar el trabajo académico por el tipo de tarea. Seleccionar una sola ruta principal; no cargar todas las bases ni todos los módulos del dominio.

| Tarea | Entrada | Carga inicial |
| --- | --- | --- |
| Revisar, completar o explicar un notebook de curso | [notebooks/README.md](notebooks/README.md) | Base de notebooks y un perfil pertinente; checklist solo en revisión/cierre. |
| Diseñar, desarrollar o redactar una tesis MTI con su contexto de trabajo | [tesis-mti/README.md](tesis-mti/README.md) | Base MTI y un módulo principal; complementos solo por necesidad. |
| Preparar una revisión independiente de tesis o contrastar informes externos | [evaluacion-cruzada-tesis/SKILL.md](evaluacion-cruzada-tesis/SKILL.md) | Protocolo de evaluación; no transferir bases ni decisiones del proyecto a la lectura independiente. |

## Fronteras

- `notebooks/` conserva las instrucciones para laboratorios, tareas, enunciados, pautas y celdas Jupyter. Sus nombres de archivo permanecen estables dentro del subdirectorio.
- `tesis-mti/` conserva los once módulos de asesoría académica MTI. El conocimiento de contexto es pertinente para esa asesoría, pero no para la primera revisión independiente.
- `evaluacion-cruzada-tesis/` prepara una lectura de todo el manuscrito por cada revisor y compara después informes emitidos por separado. Una sesión que ya conoce decisiones de la tesis debe preparar el paquete, no presentarse como revisor independiente.
- Los dominios de investigación, datos, geoespacial, software y lenguaje complementan una tarea concreta. No se cargan automáticamente ni sustituyen requisitos institucionales verificados.

## Uso y distribución

La fuente de mantenimiento es esta biblioteca. Las copias instaladas en herramientas son derivadas y no se editan como fuente alternativa.

El distribuidor de `skills/skill-globales/` no recorre este dominio. Para una plataforma sin soporte de skills, usar el prompt autocontenido de `evaluacion-cruzada-tesis/assets/prompt_revision_independiente.md` junto con el manuscrito en una conversación nueva. Guardar evaluaciones solo cuando se solicite, con versión y sin sobrescribir informes individuales.
