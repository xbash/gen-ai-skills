# Dominio: Oracle DBA 19c

Dominio para operar y diagnosticar bases Oracle 19c en producción sobre Linux. Redacción propia a partir de la documentación oficial 19c; cada módulo cita libro y edición.

## Carga selectiva

`README` + `instrucciones_base_oracle.md` + **un** módulo según la tarea. Agregar otro solo por dependencia concreta. Usar `checklist_cambio_oracle.md` antes de ejecutar y al cerrar un cambio.

## Router

| Síntoma o tarea | Módulo |
| --- | --- |
| Instalar, parchear, AutoUpgrade, downgrade | [instalacion_actualizacion_reglas.md](instalacion_actualizacion_reglas.md) |
| Arranque/parada, alert.log, tablespaces, temp, undo, redo detenido, parámetros, sesiones, jobs, inválidos | [administracion_reglas.md](administracion_reglas.md) |
| RMAN, FRA, pérdida de archivos, corrupción, flashback, PITR, DUPLICATE | [respaldo_recuperacion_reglas.md](respaldo_recuperacion_reglas.md) |
| CDB/PDB: violaciones, clonar, unplug/plug, relocate, usuarios, recursos | [multitenant_reglas.md](multitenant_reglas.md) |
| Instancia ASM, disk groups, discos, rebalanceo | [asm_reglas.md](asm_reglas.md) |
| Lentitud, CPU, I/O, memoria, waits, bloqueos, SQL, planes, estadísticas | [rendimiento_reglas.md](rendimiento_reglas.md) |
| Lag, gap, transporte/apply, switchover, failover, standby | [data_guard_reglas.md](data_guard_reglas.md) |
| Clúster, nodo expulsado, OCR/voting, SCAN/VIP, servicios, waits `gc` | [rac_reglas.md](rac_reglas.md) |

Combinaciones frecuentes: parcheo en clúster (instalación + RAC); redo detenido por FRA (administración + respaldo); lentitud en RAC (rendimiento + RAC).

## Límites

- No cubre Seguridad como área, ni versiones distintas de 19c.
- Los comandos se derivan de la documentación y no se han probado en una base: validar en un ambiente no productivo.
- Bugs y parches concretos requieren My Oracle Support.
