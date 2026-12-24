# Rendimiento y ajuste — Oracle 19c
## Alcance y cuándo cargar
Cargar ante lentitud general, CPU, I/O, memoria, waits, bloqueos, SQL lento, cambios de plan, estadísticas, SQL Plan Management o traza SQL.
Se usa junto con `instrucciones_base_oracle.md`.
Cada sección separa la ruta **sin pack** de la ruta **[DIAG]** (Diagnostics Pack) o **[TUNING]** (Tuning Pack, exige Diagnostics).

## Antes de actuar
- Fijar síntoma, ventana horaria, alcance (una sesión, una SQL, toda la instancia) y qué cambió.
- Comprobar licencia antes de cualquier ruta marcada: `control_management_pack_access` indica lo habilitado, no lo contratado.
- En RAC, repetir por instancia con `gv$`. En CDB, anotar el contenedor.
- Comparar contra una línea base del mismo horario y carga. Un cambio por vez, midiendo después.
- Las vistas `v$` acumulan desde el arranque de la instancia: para medir una ventana, tomar dos muestras y restar.

## Lentitud general

**Diagnóstico** (sin pack)
```sql
SELECT * FROM v$sys_time_model;
SELECT event, total_waits, time_waited_micro FROM v$system_event ORDER BY time_waited_micro DESC;
SELECT * FROM v$system_wait_class;
SELECT sid, serial#, username, event FROM v$session WHERE username IS NOT NULL;
SELECT * FROM v$osstat;
```
Si el sitio tiene Statspack instalado, usar su reporte para el intervalo (instalación y uso no están en estas fuentes).
**[DIAG]** Reporte AWR y hallazgos ADDM del intervalo; `awrddrpt.sql` compara contra un periodo bueno.
```sql
@$ORACLE_HOME/rdbms/admin/awrrpt.sql
@$ORACLE_HOME/rdbms/admin/awrddrpt.sql
@$ORACLE_HOME/rdbms/admin/ashrpt.sql
```
`ashrpt.sql` sirve para picos cortos que el promedio de AWR diluye. ADDM: vistas `DBA_ADDM_*` y `DBA_ADVISOR_*`.

**Interpretación**
- Comparar DB CPU con DB time: si la mayor parte es CPU, ir a «CPU»; si son esperas, ir al evento dominante.
- Ignorar eventos idle. Un evento con muchas esperas y poco tiempo no es el cuello de botella.
- Las tasas de aciertos (hit ratios) solas no prueban un problema.
- **Acción:** ninguna todavía; elegir la sección según la evidencia. Si hace falta un punto de medición AWR **[DIAG]** (escribe en `SYSAUX`, impacto bajo):
```sql
EXEC DBMS_WORKLOAD_REPOSITORY.CREATE_SNAPSHOT();
```

- **Verificación:** repetir las mismas consultas en la misma ventana y comparar.
- **Rollback:** no requiere; el snapshot expira según la retención.

## CPU

**Diagnóstico**
- Sistema operativo: `sar -u`, `vmstat`; base: `v$osstat`, `v$sysmetric_history`.
- SQL que más consume:
```sql
SELECT sql_id, child_number, executions, cpu_time, elapsed_time, buffer_gets, parse_calls
FROM v$sql ORDER BY cpu_time DESC FETCH FIRST 15 ROWS ONLY;
```
**[DIAG]** Secciones de SQL por CPU del reporte AWR.

**Interpretación**
- CPU agotada: tiempo idle e I/O wait casi nulos (menos de 5 %) con carga normal o baja.
- Descartar primero procesos ajenos a Oracle, paginación y swapping.
- `parse_calls` cercano a `executions` sugiere parseo excesivo; muchas sentencias que solo difieren en literales, falta de binds.
- `buffer_gets` altos por ejecución apuntan al plan, no al hardware.
- **Acción**
- Ajustar la SQL responsable (ver «SQL lento»).
- Literales: corregir la aplicación. `CURSOR_SHARING=FORCE` es paliativo de efecto global: puede cambiar planes; probar antes por sesión.
- Reparto de CPU: Resource Manager o instance caging; requiere diseño y ventana.
```sql
-- ADVERTENCIA: afecta al parseo de toda la instancia. Anotar el valor previo.
ALTER SYSTEM SET cursor_sharing = 'FORCE' SCOPE=MEMORY;
```

- **Verificación:** CPU del SO y `cpu_time` por ejecución.
- **Rollback:** `ALTER SYSTEM SET cursor_sharing = '<valor_previo>' SCOPE=MEMORY;`

## I/O

**Diagnóstico**
```sql
SELECT event, total_waits, time_waited_micro FROM v$system_event
WHERE event IN ('db file sequential read','db file scattered read','db file parallel write',
                'log file parallel write','log file sync','direct path read temp','free buffer waits');
SELECT * FROM v$iostat_file;
SELECT * FROM v$iostat_function;
```
Contrastar con `iostat` y `sar` del mismo intervalo. Objeto de la sesión que espera lectura:
```sql
SELECT o.owner, o.object_name, o.object_type, s.sid, s.event
FROM v$session s JOIN dba_objects o ON o.data_object_id = s.row_wait_obj#
WHERE s.event LIKE 'db file%read';
```
**[DIAG]** Secciones de I/O por tablespace/archivo y «SQL ordered by Reads» del AWR.

**Interpretación**
- `db file sequential read`: lectura de un bloque (índices). `db file scattered read`: multibloque (full scans).
- Latencia alta (`SMALL_SYNC_READ_LATENCY`, en ms) indica almacenamiento; volumen alto con latencia sana indica SQL.
- `log file sync` alto: comparar con `log file parallel write`. Si ambos suben, redo lento; si solo sync, revisar frecuencia de commits y CPU.
- **Acción:** primero reducir I/O (planes, índices, estadísticas, caché); después almacenamiento. `DBMS_RESOURCE_MANAGER.CALIBRATE_IO` genera carga fuerte: no ejecutarlo con usuarios activos.
- **Verificación:** latencia y número de lecturas en la misma ventana.
- **Rollback:** el diagnóstico no cambia estado; cada cambio posterior define el suyo.

## Memoria (SGA y PGA)

**Diagnóstico**
```sql
SELECT * FROM v$sga_target_advice;
SELECT * FROM v$memory_target_advice;
SELECT * FROM v$db_cache_advice;
SELECT * FROM v$shared_pool_advice;
SELECT * FROM v$pgastat;
SELECT * FROM v$pga_target_advice;
SELECT * FROM v$sql_workarea_active;
SELECT * FROM v$process_memory;
```
SO: `vmstat`, `sar`, `v$osstat` para paginación y swapping.
**[DIAG]** Secciones de advisories de memoria del AWR y hallazgos ADDM.

**Interpretación**
- Paginación del SO pesa más que cualquier advisory: no agrandar memoria si el host ya pagina.
- PGA: `over allocation count` mayor que 0 o `estd_overalloc_count` distinto de 0 indican objetivo insuficiente.
- `PGA_AGGREGATE_TARGET` es un objetivo; `PGA_AGGREGATE_LIMIT` es el límite duro y puede abortar llamadas o sesiones.
- Ejecuciones multipass frecuentes en `v$sql_workarea_histogram` indican PGA corta.
- Las advisories son estimaciones: elegir donde la curva de beneficio se aplana.
- **Acción** — ADVERTENCIA: redimensionar en caliente puede provocar esperas breves; en RAC fijar `SID`. Anotar valores previos (`SHOW PARAMETER sga`, `SHOW PARAMETER pga`) y verificar memoria libre y HugePages con el SA.
```sql
ALTER SYSTEM SET pga_aggregate_target = <valor> SCOPE=BOTH;
-- no mayor que sga_max_size
ALTER SYSTEM SET sga_target = <valor> SCOPE=BOTH;
```

- **Verificación:** `v$pgastat`, advisories, paginación del SO.
- **Rollback:** repetir `ALTER SYSTEM SET` con el valor previo. Si se usó `SCOPE=SPFILE`, requiere reinicio también para revertir.

## Waits de concurrencia (buffer, latch, shared pool)

**Diagnóstico**
```sql
SELECT sid, event, p1, p2, p3 FROM v$session_wait
WHERE event LIKE 'latch%' OR event = 'buffer busy waits';
-- buscar los segmentos con más buffer busy waits
SELECT * FROM v$segment_statistics;
SELECT * FROM v$event_histogram WHERE event = '<evento>';
```
**[DIAG]** ASH (`v$active_session_history`, `ashrpt.sql`) para ubicar SQL y objeto en el momento del pico.

**Interpretación**
- `buffer busy waits`: el bloque en `p3`/clase y el segmento deciden el remedio (bloque de datos caliente, cabecera de segmento, undo).
- Latches de `library cache` y `shared pool`: casi siempre parseo excesivo; revisar binds e invalidaciones.
- `cache buffers chains`: bloques calientes, normalmente una SQL que lee lo mismo muchas veces.
- `free buffer waits`: DBWR no vacía a tiempo; revisar escritura y tamaño del cache.
- **Acción:** corregir la SQL o el diseño del segmento. No tocar parámetros ocultos.
- **Verificación:** tiempo del evento en la ventana.
- **Rollback:** según el cambio aplicado; reorganizaciones y cambios de diseño necesitan plan propio.

## Bloqueos

**Diagnóstico**
```sql
SELECT DECODE(request,0,'Holder: ','Waiter: ')||sid sess, id1, id2, lmode, request, type
FROM v$lock
WHERE (id1,id2,type) IN (SELECT id1,id2,type FROM v$lock WHERE request > 0)
ORDER BY id1, request;
SELECT sid, serial#, username, event FROM v$session WHERE event LIKE 'enq:%';
```
En RAC, usar las vistas `gv$` equivalentes e incluir `inst_id`.
**[DIAG]** ASH para reconstruir un bloqueo que ya terminó.

**Interpretación**
- `enq: TX - row lock contention`: modo 6 es fila tomada por otra transacción; modo 4 puede ser clave única duplicada, índice bitmap o transacción preparada.
- `enq: TX - allocate ITL entry`: sin espacio ITL en el bloque (`INITRANS`).
- `enq: TX - index contention`: espera por división de bloque de índice.
- Esperas `TM` recurrentes: revisar claves foráneas sin índice.
- **Acción:** pedir al dueño de la sesión bloqueante `COMMIT` o `ROLLBACK`. Para terminar sesiones ver [Sesiones y bloqueos](administracion_reglas.md#sesiones-y-bloqueos): confirmar con el negocio y asumir que la transacción se revierte sin vuelta atrás.
Crear índices de FK o cambiar `INITRANS` es DDL: requiere ventana; `INITRANS` solo aplica a bloques nuevos sin reorganizar.

- **Verificación:** sin filas con `request > 0`.
- **Rollback:** `DROP INDEX` del índice creado, o `ALTER TABLE ... INITRANS <previo>`.

## SQL lento

**Diagnóstico** (sin pack)
```sql
SELECT sql_id, child_number, plan_hash_value, executions, elapsed_time, cpu_time,
       buffer_gets, disk_reads
FROM v$sql WHERE sql_id = '&sql_id';
SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY_CURSOR('&sql_id', NULL, 'ALLSTATS LAST'));
```
Para filas reales, la SQL debe ejecutarse con el hint `GATHER_PLAN_STATISTICS` (o `statistics_level=ALL` en la sesión). Ejecutar una DML para medirla la ejecuta de verdad. `EXPLAIN PLAN` da solo un estimado, que puede diferir del plan real.

**[TUNING]** Monitoreo en vivo y SQL Tuning Advisor:
```sql
SELECT DBMS_SQL_MONITOR.REPORT_SQL_MONITOR(sql_id => '&sql_id') FROM dual;
VARIABLE tname VARCHAR2(64)
EXEC :tname := DBMS_SQLTUNE.CREATE_TUNING_TASK(sql_id => '&sql_id');
EXEC DBMS_SQLTUNE.EXECUTE_TUNING_TASK(:tname);
SELECT DBMS_SQLTUNE.REPORT_TUNING_TASK(:tname) FROM dual;
```

**Interpretación**
- Buscar la primera operación donde filas estimadas y reales divergen mucho: suele ser estadística, histograma, correlación de columnas o bind.
- Dividir tiempo y lecturas por `executions` antes de comparar.
- **Acción:** corregir estadísticas, SQL o índices. **[TUNING]** Aceptar un SQL profile — ADVERTENCIA: altera el plan en producción:
```sql
EXEC :p := DBMS_SQLTUNE.ACCEPT_SQL_PROFILE(task_name => :tname, name => 'PRF_&sql_id');
```
(declarar antes `VARIABLE p VARCHAR2(128)`).

- **Verificación:** nuevo `plan_hash_value`, tiempo y lecturas por ejecución; `dba_sql_profiles`.
- **Rollback:** `EXEC DBMS_SQLTUNE.DROP_SQL_PROFILE(name => 'PRF_&sql_id');`

## El plan cambió

**Diagnóstico**
```sql
SELECT sql_id, child_number, plan_hash_value, executions, elapsed_time,
       is_bind_sensitive, is_bind_aware
FROM v$sql WHERE sql_id = '&sql_id';
SELECT * FROM v$sql_shared_cursor WHERE sql_id = '&sql_id';
SELECT table_name, last_analyzed, stale_stats FROM dba_tab_statistics
WHERE owner = '&owner' AND table_name = '&tabla';
SELECT * FROM dba_tab_stats_history WHERE owner = '&owner' AND table_name = '&tabla';
```
**[DIAG]** Historia del plan: `DBMS_XPLAN.DISPLAY_AWR`/`DISPLAY_WORKLOAD_REPOSITORY` y `awrsqrpt.sql`.

**Interpretación**
- Causas habituales: estadísticas nuevas, sensibilidad a binds, cambio de parámetros del optimizador, DDL o índices, versión/parche.
- `v$sql_shared_cursor` explica por qué hay varios hijos.
- `DBMS_XPLAN.COMPARE_PLANS` contrasta el plan bueno con el malo.
- Si el plan bueno ya no está en el cursor cache ni hay AWR, no se puede fijar desde aquí.
- **Acción:** fijar el plan bueno con SPM (sección siguiente) o restaurar estadísticas.
- **Verificación:** `plan_hash_value` y tiempos por ejecución.
- **Rollback:** el de la acción elegida.

## SQL Plan Management

**Diagnóstico**
```sql
SHOW PARAMETER sql_plan_baselines
SELECT sql_handle, plan_name, origin, enabled, accepted, fixed, sql_text
FROM dba_sql_plan_baselines;
SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY_SQL_PLAN_BASELINE(sql_handle => '&sql_handle'));
```

**Interpretación**
- Por defecto se usan baselines (`optimizer_use_sql_plan_baselines=true`) y no se capturan (`optimizer_capture_sql_plan_baselines=false`).
- Planes no aceptados no se usan hasta evolucionarlos. Un plan `FIXED` tiene prioridad sobre los no fijos.
- **Acción** — ADVERTENCIA: cargar un plan lo deja aceptado y en uso. Confirmar antes que el cursor cache contiene el plan bueno; se cargan todos los planes del `sql_id` presentes, incluido el malo.
```sql
VARIABLE n NUMBER
EXEC :n := DBMS_SPM.LOAD_PLANS_FROM_CURSOR_CACHE(sql_id => '&sql_id');
-- quitar el plan malo, identificado con DISPLAY_SQL_PLAN_BASELINE
EXEC :n := DBMS_SPM.DROP_SQL_PLAN_BASELINE(sql_handle => '&sql_handle', plan_name => '&plan_malo');
```
**[DIAG]** `DBMS_SPM.LOAD_PLANS_FROM_AWR` recupera el plan bueno desde AWR.
Evolución: `CREATE_EVOLVE_TASK`, `EXECUTE_EVOLVE_TASK`, `REPORT_EVOLVE_TASK`, `IMPLEMENT_EVOLVE_TASK` de `DBMS_SPM`; revisar el reporte antes de implementar. La tarea automática es `SYS_AUTO_SPM_EVOLVE_TASK`.

- **Verificación:** `dba_sql_plan_baselines` y el plan real con `DISPLAY_CURSOR`.
- **Rollback:** `DROP_SQL_PLAN_BASELINE` con el `sql_handle`/`plan_name` cargado. Un plan borrado solo vuelve si aún está en cursor cache, AWR o una copia en staging table.

## Estadísticas del optimizador

**Diagnóstico**
```sql
SELECT table_name, partition_name, num_rows, last_analyzed, stale_stats
FROM dba_tab_statistics WHERE owner = '&owner';
SELECT * FROM dba_autotask_client WHERE client_name = 'auto optimizer stats collection';
SELECT DBMS_STATS.GET_STATS_HISTORY_AVAILABILITY FROM dual;
```
`DBMS_STATS.FLUSH_DATABASE_MONITORING_INFO` actualiza los metadatos de cambios antes de evaluar obsolescencia.

**Interpretación**
- Revisar `stale_stats`, estadísticas ausentes, bloqueadas y si la tarea automática corre.
- Tablas volátiles: valorar estadísticas dinámicas con `LOCK_TABLE_STATS`.
- **Acción** — ADVERTENCIA: recolectar puede cambiar planes e invalidar cursores; hacerlo en ventana. Anotar hora previa.
```sql
EXEC DBMS_STATS.GATHER_TABLE_STATS('&owner','&tabla');
```
Cambio controlado con estadísticas pendientes:
```sql
EXEC DBMS_STATS.SET_TABLE_PREFS('&owner','&tabla','publish','false');
EXEC DBMS_STATS.GATHER_TABLE_STATS('&owner','&tabla');
ALTER SESSION SET optimizer_use_pending_statistics = true;
```
Prueba las SQL. Solo si mejoran, publica:
```sql
EXEC DBMS_STATS.PUBLISH_PENDING_STATS('&owner','&tabla');
```
Si no, descarta:
```sql
EXEC DBMS_STATS.DELETE_PENDING_STATS('&owner','&tabla');
```
En ambos casos, restaura la preferencia:
```sql
EXEC DBMS_STATS.SET_TABLE_PREFS('&owner','&tabla','publish','true');
```

- **Verificación:** `last_analyzed` y plan de las SQL afectadas.
- **Rollback:** restaurar a una hora dentro del historial disponible (no recupera estadísticas definidas por el usuario ni las generadas con `ANALYZE`):
```sql
EXEC DBMS_STATS.RESTORE_TABLE_STATS('&owner','&tabla', TO_TIMESTAMP('&ts','YYYY-MM-DD:HH24:MI:SS'));
```
## Traza SQL y TKPROF

**Diagnóstico**
```sql
SELECT sid, serial#, username FROM v$session WHERE username = '&usuario';
SELECT * FROM dba_enabled_traces;
```

**Interpretación:** trazar la unidad más pequeña posible (sesión, client id o servicio/módulo). La traza de base completa (`DATABASE_TRACE_ENABLE`) genera gran volumen en `DIAGNOSTIC_DEST`.

**Acción** — ADVERTENCIA: sobrecarga y disco; `binds => true` puede escribir datos sensibles en el archivo.
```sql
EXEC DBMS_MONITOR.SESSION_TRACE_ENABLE(session_id => &sid, serial_num => &serial, waits => true, binds => false);
```
Por cliente o servicio: `CLIENT_ID_TRACE_ENABLE`, `SERV_MOD_ACT_TRACE_ENABLE`. Luego, en el servidor:
```bash
trcsess output=sesion.trc <criterios> *.trc
tkprof sesion.trc sesion.txt sys=no waits=yes
```
Archivo de la propia sesión: `SELECT value FROM v$diag_info WHERE name = 'Default Trace File';`

- **Verificación:** `dba_enabled_traces` sin la traza y archivo generado. En TKPROF, mirar elapsed, lecturas y esperas por sentencia.

**Rollback** (apagar siempre; el archivo se elimina según la política del sitio):
```sql
EXEC DBMS_MONITOR.SESSION_TRACE_DISABLE(session_id => &sid, serial_num => &serial);
```
## Referencias
- *Oracle Database Performance Tuning Guide 19c*, E96347-06: caps. 6-9 (AWR, ADDM, comparación, ASH), 10 (instancia y waits), 11-16 (memoria), 17 (I/O), 18 (recursos del SO).
- *Oracle Database SQL Tuning Guide 19c*, E96095-19: caps. 6 (planes), 12-18 (estadísticas), 20 (cursor sharing), 21 (monitoreo), 23 (traza), 25 (SQL Tuning Advisor), 27 (profiles), 28-29 (SPM).
