# Administración de base de datos 19c
## Alcance y cuándo cargar
Cargar ante: arranque o parada, `alert.log` y ADR, tablespaces, temp, undo, redo y archivado, parámetros, sesiones y bloqueos, listener y servicios, jobs del Scheduler u objetos inválidos.

Fuera de alcance: RMAN y recuperación, ASM, Data Guard, RAC, multitenant y tuning.
## Antes de actuar
- Aplica las instrucciones base: rol de la base, contenedor, RAC y licencias.
- Saber si la base está bajo Oracle Restart o Clusterware: en ese caso se opera con `srvctl`, no solo con SQL*Plus.
- Anotar el valor o estado previo de todo lo que se vaya a cambiar; es la base del rollback.
- Las consultas `DBA_` se ejecutan en el contenedor afectado.
## Arranque y parada

**Diagnóstico**
```sql
SELECT instance_name, status FROM v$instance;
SHOW PARAMETER spfile
```
```bash
srvctl status database -db <db_unique_name> -verbose
```

**Interpretación**
- `NOMOUNT`: solo instancia. `MOUNT`: sin acceso general. `OPEN`: normal o restringido.
- `NORMAL` espera a que se desconecten todos; `TRANSACTIONAL` espera el fin de las transacciones; `IMMEDIATE` hace rollback y desconecta; `ABORT` no hace rollback y exige recuperación de instancia al arrancar.
- Las paradas que esperan vencen a la hora con `ORA-01013`; la instancia queda en estado incierto y hay que repetir `SHUTDOWN`.
- `IMMEDIATE` puede tardar si hay transacciones largas: no lo interrumpas.

**Acción** — Advertencia: corta el servicio. Pide confirmación; `ABORT` solo si fallan los demás modos o hay urgencia real.
```sql
SHUTDOWN IMMEDIATE
```

Arranque:

```sql
STARTUP
```

Solo si hay que limitar el acceso con la base abierta:

```sql
ALTER SYSTEM ENABLE RESTRICTED SESSION;
```

Con Clusterware/Restart (parar o arrancar, según el caso):

```bash
srvctl stop database -db <db_unique_name> -stopoption immediate
```

```bash
srvctl start database -db <db_unique_name>
```
`RESTRICTED SESSION` no expulsa las sesiones ya conectadas.

- **Verificación**: `v$instance` en `OPEN`, `alert.log` sin errores nuevos, servicios arriba.
- **Rollback**: arrancar lo detenido (o detener lo arrancado); `ALTER SYSTEM DISABLE RESTRICTED SESSION`. Las transacciones revertidas por la parada no se recuperan.
## Errores, alert.log y ADR

**Diagnóstico**
```sql
SELECT name, value FROM v$diag_info ORDER BY name;
```
- `Diag Trace`: alert log en texto y trazas. `Diag Alert`: alert log XML.
- `adrci`: `SHOW HOMES` y `SET HOMEPATH` para elegir el home. Instancia de base, ASM y listener tienen homes distintos.

**Interpretación**
- Buscar `ORA-00600` (error interno), `ORA-01578` (bloque corrupto), `ORA-00060` (deadlock), `ORA-04031` (memoria) y errores de LGWR o ARCn (I/O).
- Los errores críticos generan incidente y dumps en `incident`.
- Correlaciona la hora del síntoma con cambios, arranques y parámetros que el log registra.

**Acción**: ante `ORA-00600` o corrupción, empaqueta el incidente y abre SR (Support Workbench o ADRCI). No borres trazas de un problema abierto.

Borrar el alert log o purgar ADR (`PURGE` de ADRCI) libera espacio pero destruye evidencia: copia antes. Sin rollback.

- **Verificación**: espacio liberado en el filesystem y sin nuevos errores.
- **Rollback**: restaurar la copia guardada; lo purgado sin copia se pierde.
## Tablespace lleno (ORA-01653, ORA-01654)

**Diagnóstico**
```sql
SELECT * FROM dba_outstanding_alerts;
SELECT tablespace_name, file_name, blocks, autoextensible
  FROM dba_data_files WHERE tablespace_name = '<TS>';
SELECT tablespace_name, SUM(blocks) libres, MAX(blocks) mayor
  FROM dba_free_space WHERE tablespace_name = '<TS>' GROUP BY tablespace_name;
SELECT * FROM dba_resumable;
```

**Interpretación**
- Los umbrales por defecto de las alertas de espacio son 85% (aviso) y 97% (crítico). No hay alertas para tablespaces offline o de solo lectura.
- Con `AUTOEXTEND`, el error implica `MAXSIZE` alcanzado, disco lleno o extensión imposible: verifica el filesystem o disk group antes de añadir nada.
- Sentencias suspendidas (`statement suspended, wait error to be cleared` en `v$session_wait`) siguen solas al liberar espacio.
- Un tablespace bigfile no admite `ADD DATAFILE`: se redimensiona.
- Cuota de usuario agotada y máximo de extents (`ORA-01631`, `ORA-01632`) son causas distintas de falta de espacio.

**Acción** — Advertencia: consume almacenamiento; reducir después no siempre es posible.
```sql
ALTER TABLESPACE <ts> ADD DATAFILE '<ruta>' SIZE <n>M;
ALTER DATABASE DATAFILE '<ruta>' RESIZE <n>M;
ALTER TABLESPACE <ts_bigfile> RESIZE <n>G;
ALTER TABLESPACE <ts_bigfile> AUTOEXTEND ON NEXT <n>M;
```
Para recuperar espacio sin crecer, el Segment Advisor y el shrink de segmentos (capítulo 19).

- **Verificación**: repetir el diagnóstico y reintentar la operación.
- **Rollback**: `RESIZE` al tamaño anterior (falla si ya hay datos más allá) o `ALTER DATABASE DATAFILE '<ruta>' AUTOEXTEND OFF`. Quitar un datafile añadido tiene restricciones (capítulo 14): trátalo como irreversible.
## Temporal lleno

**Diagnóstico**
```sql
SELECT * FROM dba_temp_free_space;
SELECT * FROM v$tempseg_usage;
SELECT * FROM v$sort_segment;
SELECT property_value FROM database_properties
 WHERE property_name = 'DEFAULT_TEMP_TABLESPACE';
```

**Interpretación**
- El espacio de un sort terminado no se devuelve: queda libre para reutilizar. Un temporal grande pero con libre no está lleno.
- `v$tempseg_usage` identifica quién consume ahora; corrige ese SQL antes de crecer de forma indefinida.

**Acción** — Advertencia: añadir consume disco; `DROP INCLUDING DATAFILES` borra el archivo.
```sql
ALTER TABLESPACE <temp> ADD TEMPFILE '<ruta>' SIZE <n>M;
ALTER DATABASE TEMPFILE '<ruta>' RESIZE <n>M;
ALTER TABLESPACE <temp> SHRINK SPACE KEEP <n>M;
```
`SHRINK SPACE` es en línea.

- **Verificación**: `dba_temp_free_space`.
- **Rollback**: tras añadir, `ALTER DATABASE TEMPFILE '<ruta>' DROP INCLUDING DATAFILES` (confirmar); tras redimensionar o reducir, `RESIZE` al valor previo.
## Undo y "snapshot too old" (ORA-01555)

**Diagnóstico**
```sql
SHOW PARAMETER undo
SELECT tablespace_name, retention FROM dba_tablespaces;
SELECT tablespace_name, file_name, blocks, autoextensible FROM dba_data_files
 WHERE tablespace_name = '<UNDO_TS>';
SELECT begin_time, end_time, tuned_undoretention FROM v$undostat ORDER BY end_time;
```
`v$undostat` cubre 4 días en intervalos de 10 minutos; lo anterior está en `dba_hist_undostat` (Diagnostics Pack).

**Interpretación**
- Compara `tuned_undoretention` (segundos) con la duración de la consulta o el flashback que falla.
- Undo de tamaño fijo: `UNDO_RETENTION` se ignora; la retención depende del tamaño.
- Con `AUTOEXTEND`: intenta respetar `UNDO_RETENTION`; al llegar a `MAXSIZE` puede sobrescribir undo no expirado.
- Los LOB no se autoajustan: dependen de `UNDO_RETENTION`.
- `RETENTION GUARANTEE` protege las consultas a costa de que fallen los DML si falta espacio.

**Acción** — Advertencia: cambia espacio y retención; con `GUARANTEE` pueden fallar múltiples DML.
```sql
ALTER SYSTEM SET UNDO_RETENTION = <seg>;
ALTER DATABASE DATAFILE '<ruta_undo>' RESIZE <n>M;
ALTER TABLESPACE <undo_ts> RETENTION GUARANTEE;
```
En CDB, `UNDO_RETENTION` se fija por PDB para que persista. El Undo Advisor (`DBMS_ADVISOR`) usa AWR: requiere Diagnostics Pack. Reducir la duración de la consulta suele ser preferible.

- **Verificación**: nueva ejecución sin error y `tuned_undoretention` coherente.
- **Rollback**: restaurar `UNDO_RETENTION` y tamaño previos; `ALTER TABLESPACE <undo_ts> RETENTION NOGUARANTEE`.
## Redo y archivado detenidos (destino o FRA llenos)
Síntoma: la base parece colgada, los DML no avanzan.

**Diagnóstico**
```sql
ARCHIVE LOG LIST
SELECT group#, thread#, sequence#, members, archived, status FROM v$log;
SELECT group#, status, member FROM v$logfile;
SELECT * FROM v$archive_dest;
SHOW PARAMETER db_recovery_file_dest
SHOW PARAMETER log_archive
```
Revisa también el `alert.log` y el filesystem o disk group de destino.

**Interpretación**
- Un grupo no se reutiliza hasta archivarse en los destinos exigidos (`MANDATORY` y `LOG_ARCHIVE_MIN_SUCCEED_DEST`).
- Destino `MANDATORY` fallido detiene la base; uno `OPTIONAL` permite sobrescribir.
- `REOPEN` fija el reintento (300 s por defecto); sin él no se reintenta tras un error.
- Miembro `INVALID`: inaccesible. `STALE`: posiblemente incompleto.

**Acción**, de menor a mayor riesgo:

1. Liberar o ampliar espacio. Los archivelogs se respaldan y borran con RMAN, no con comandos del sistema operativo.
2. Ampliar la FRA (requiere disco real):
```sql
ALTER SYSTEM SET DB_RECOVERY_FILE_DEST_SIZE = <n>G;
```
3. Diferir un destino remoto caído. Advertencia: abre un hueco en la standby que puede requerir transferencia manual.
```sql
ALTER SYSTEM SET LOG_ARCHIVE_DEST_STATE_<n> = DEFER;
```
4. Si los cambios de log son el cuello, añadir grupos:
```sql
ALTER DATABASE ADD LOGFILE ('<ruta1>', '<ruta2>') SIZE <n>M;
ALTER SYSTEM SWITCH LOGFILE;
```
5. Último recurso, log corrupto que bloquea el archivado. **Sin rollback**: los backups anteriores pueden dejar de ser recuperables; respalda la base inmediatamente después. Confirmación explícita.
```sql
ALTER DATABASE CLEAR LOGFILE GROUP <n>;
```
Solo si el grupo no está archivado:
```sql
ALTER DATABASE CLEAR UNARCHIVED LOGFILE GROUP <n>;
```

- **Verificación**: `ALTER SYSTEM SWITCH LOGFILE` completa y `v$archive_dest` sin error.
- **Rollback**: `LOG_ARCHIVE_DEST_STATE_<n> = ENABLE`; restaurar el tamaño previo de la FRA; `ALTER DATABASE DROP LOGFILE GROUP <n>` solo si está inactivo y archivado, y luego borrar sus archivos si no son OMF.

Cambiar el modo `ARCHIVELOG` exige parada, `STARTUP MOUNT` y backup antes y después.
## Parámetros de inicialización

**Diagnóstico**
```sql
SHOW PARAMETER <nombre>
SELECT name, value FROM v$system_parameter WHERE name = '<nombre>';
SELECT * FROM v$spparameter WHERE name = '<nombre>';
```

**Interpretación**
- `SCOPE=MEMORY`: inmediato, no persiste. `SPFILE`: al próximo arranque (único para estáticos). `BOTH`: ambos; es el defecto si arrancó con spfile.
- En listas (p. ej. `LOG_ARCHIVE_DEST_n`) el valor nuevo reemplaza la lista completa.
- En PDB, `RESET` hace que el contenedor vuelva a heredar de su raíz.

**Acción** — Advertencia: un valor inválido en spfile puede impedir el arranque. Respalda antes:
```sql
CREATE PFILE='<ruta>/pfile_antes.ora' FROM SPFILE;
ALTER SYSTEM SET <param> = <valor> SCOPE = BOTH COMMENT = '<ticket>';
```

- **Verificación**: comparar memoria (`v$system_parameter`) y spfile (`v$spparameter`).
- **Rollback**: `ALTER SYSTEM SET` con el valor anterior, o `ALTER SYSTEM RESET <param> SCOPE = BOTH` si no estaba definido. Si no arranca: `STARTUP PFILE='<ruta>/pfile_antes.ora'` y `CREATE SPFILE FROM PFILE='<ruta>/pfile_antes.ora'`.
## Sesiones y bloqueos

**Diagnóstico**
```sql
SELECT * FROM dba_waiters;
SELECT * FROM dba_blockers;
SELECT * FROM v$lock;
SELECT inst_id, sid, blocking_instance, blocking_session FROM gv$session WHERE blocking_session IS NOT NULL;
SELECT inst_id, sid, serial#, username, status, server, sql_id
  FROM gv$session WHERE username = '<usuario>';
```

**Interpretación**
- `dba_waiters` y `dba_blockers` requieren `catblock.sql`; sin él, usa `blocking_session`.
- Identifica el bloqueador raíz (bloquea y no espera) antes de matar a nadie.
- `INACTIVE` puede retener bloqueos con una transacción abierta.
- `KILLED` con `SERVER` distinto de `PSEUDO`: marcada, todavía en rollback o I/O de red; los recursos siguen retenidos.

**Acción** — Advertencia: hay rollback de la transacción, que puede tardar. Preferir primero contactar al dueño y luego cancelar la sentencia.
```sql
ALTER SYSTEM CANCEL SQL '<sid>, <serial#>, @<inst_id>, <sql_id>';
```
Solo si cancelar no basta (en RAC, `@<inst_id>` apunta a la instancia de la sesión):
```sql
ALTER SYSTEM KILL SESSION '<sid>,<serial#>,@<inst_id>';
```
Con Application Continuity, `NOREPLAY` evita que se reejecute. Para todas las sesiones de un servicio en la instancia actual: `DBMS_SERVICE.DISCONNECT_SESSION`.

- **Verificación**: `blocking_session` sin la cadena y sesión ausente o `KILLED`/`PSEUDO`.
- **Rollback**: no existe; el trabajo sin commit se pierde.
## Listener y servicios

**Diagnóstico**
```bash
srvctl status listener -verbose
srvctl status service -db <db_unique_name>
```
```sql
SELECT * FROM v$active_services;
SHOW PARAMETER local_listener
```

**Interpretación**
- El listener atiende conexiones de servicios registrados; admite registro dinámico. Base abierta con servicio ausente impide conectar aunque el listener esté arriba.
- En 19c `SERVICE_NAMES` está deprecado: gestionar con `srvctl` o `DBMS_SERVICE`.
- Sin Oracle Restart ni Clusterware, los `srvctl` no aplican; el diagnóstico de red está en Net Services Administrator's Guide.

**Acción** — Advertencia: afecta las conexiones nuevas.
```bash
srvctl start listener -listener <nombre>
srvctl start service -db <db_unique_name> -service <servicio>
srvctl add service -db <db_unique_name> -service <servicio>
```

- **Verificación**: `srvctl status` y conexión de prueba por el servicio.
- **Rollback**: detener o eliminar con `srvctl` solo lo que se inició o creó (sintaxis en el capítulo 4).
## Jobs del Scheduler

**Diagnóstico**
```sql
SELECT owner, job_name, state FROM dba_scheduler_jobs;
SELECT * FROM dba_scheduler_running_jobs;
SELECT log_date, job_name, operation, status FROM dba_scheduler_job_log
 WHERE job_name = '<JOB>' ORDER BY log_date;
SELECT * FROM dba_scheduler_job_run_details WHERE job_name = '<JOB>';
```

**Interpretación**
- `DISABLED`: desactivado a mano o porque se eliminó su clase, programa, chain, schedule o ventana.
- `BROKEN`: superó `max_failures`; no corre hasta corregirlo. `FAILED`: ejecución única fallida. `COMPLETED`: alcanzó `end_date` o `max_runs`.
- El nivel de logging puede omitir las ejecuciones correctas.
- En Data Guard y PDB confirma que estás en la base donde el job debe correr.

**Acción** — Advertencia: ejecutar o detener un job afecta datos; al detenerlo solo se revierte la transacción en curso y puede quedar inconsistencia.
Ejecutar ahora:
```sql
EXEC DBMS_SCHEDULER.RUN_JOB('<owner.job>', use_current_session => FALSE);
```
Detener una ejecución en curso:
```sql
EXEC DBMS_SCHEDULER.STOP_JOB('<owner.job>');
```
Desactivar:
```sql
EXEC DBMS_SCHEDULER.DISABLE('<owner.job>');
```
Activar:
```sql
EXEC DBMS_SCHEDULER.ENABLE('<owner.job>');
```
`STOP_JOB` con `force => TRUE` termina abruptamente: solo con confirmación. `ENABLE` reinicia los contadores de ejecuciones y fallos, y el job corre según su calendario.

- **Verificación**: estado y log del job.
- **Rollback**: `ENABLE`/`DISABLE` al estado previo. Lo ya ejecutado no se deshace.
## Objetos inválidos

**Diagnóstico**
```sql
SELECT owner, object_name, object_type FROM dba_objects
 WHERE status = 'INVALID' ORDER BY owner, object_type, object_name;
```

**Interpretación**
- Se invalidan en cascada por DDL, parches o revocación de privilegios; se recompilan al usarse.
- Compara con la línea base previa al cambio: lo que ya estaba inválido no es regresión.
- Sesiones activas pueden recibir `ORA-04061`, `ORA-04064`, `ORA-04065` u `ORA-04068`; reiniciarlas.

**Acción** — Advertencia: recompilar código en uso provoca esos errores; hacerlo en ventana.
```sql
ALTER PACKAGE <owner.pkg> COMPILE REUSE SETTINGS;
EXEC DBMS_UTILITY.VALIDATE('<OWNER>', '<OBJETO>', namespace=>1);
EXEC UTL_RECOMP.RECOMP_SERIAL('<OWNER>');
EXEC UTL_RECOMP.RECOMP_PARALLEL();
```
`namespace=>2` para package body. `RECOMP_PARALLEL` sin esquema recompila toda la base y usa varias CPU.

- **Verificación**: repetir la consulta; lo que siga inválido tiene un error de compilación o una dependencia ausente.
- **Rollback**: no existe para la compilación; si la causa fue un cambio de DDL o código, se revierte ese cambio.
## Referencias
*Oracle Database Administrator's Guide, 19c*, E96348-19 (marzo 2025):
- Capítulos 2 (parámetros, servicios), 3 (arranque y parada), 4 (Oracle Restart y `srvctl`), 5 (sesiones).
- Capítulos 8 y 9 (alertas, ADR), 11 y 12 (redo y archivado), 13 y 14 (tablespaces, datafiles, temporal).
- Capítulos 16 (undo), 18 (objetos inválidos), 19 (espacio y operaciones suspendidas), 29 y 30 (Scheduler).
