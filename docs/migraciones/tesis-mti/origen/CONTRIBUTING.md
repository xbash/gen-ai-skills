# Contributing

Este proyecto mantiene un paquete plano de instrucciones Markdown para tesis MTI. El directorio completo `skills/` es el paquete funcional actual.

## Cómo agregar o modificar contenido

1. Mantener los archivos directamente bajo `skills/` salvo una justificación explícita de encapsulación, recursos propios o routing independiente.
2. Usar nombres descriptivos en minúsculas, con guiones bajos, sin hacer obligatoria una numeración prefijada.
3. Mantener una responsabilidad principal y un trigger claro por archivo.
4. Agregar o actualizar el módulo existente más cercano antes de proponer una nueva unidad.
5. Mantener `checklist_tesis_mti.md` como checklist transversal de revisión/cierre.
6. No crear subdirectorios ni `SKILL.md` por uniformidad; solo evaluarlos si existe un beneficio concreto y documentado.
7. Actualizar el mapa y el routing de `README.md` cuando cambie el inventario real del paquete.

## Carga contextual

Preservar la política: README como router, `instrucciones_base_tesis_mti.md` como base, un módulo principal por tarea, módulos secundarios por dependencia concreta y `checklist_tesis_mti.md` únicamente en revisión o cierre.

Evitar duplicar reglas extensas entre la base y los módulos. Los cambios de compactación requieren evidencia de uso y validación funcional antes de ejecutarse.

## Estilo

- Escribir en español claro, técnico y accionable.
- Evitar textos enciclopédicos o repetitivos.
- Usar listas y tablas cuando ayuden a cargar rápidamente el contexto.
- Mantener separadas las responsabilidades metodológicas, técnicas, bibliográficas y de redacción.

## Reglas de rigor

- No inventar fuentes, leyes, papers, autores, datos, guías, benchmarks ni resultados.
- Separar hechos, supuestos, interpretaciones, recomendaciones y límites.
- En dominios sensibles, incluir límites claros y criterios de derivación.
- En contenidos técnicos, incluir validación, pruebas, seguridad y criterios de rollback cuando aplique.
