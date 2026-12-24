# Data Guard 19c — operación y diagnóstico

## Alcance y cuándo cargar

Cargar ante lag, gap, errores de transporte o apply, cambios de rol (switchover, failover, reinstate), snapshot standby, modo de protección o creación de una standby física. No cubre standby lógica, far sync, cascada, fast-start failover (configuración) ni rolling upgrade.

Marcas de dónde ejecutar: **[P]** primaria, **[S]** standby, **[B]** DGMGRL (broker).
**Licencia:** standby abierta en solo lectura *con apply activo* (real-time query) requiere Active Data Guard. Sin la opción, detener apply antes de abrir y volver a `MOUNT` antes de reanudarlo.

## Antes de actuar

- Identificar el rol real de cada base: `SELECT db_unique_name, database_role, open_mode, protection_mode, protection_level, switchover_status FROM v$database;`
- Saber si hay broker: `SHOW PARAMETER dg_broker_start`. Si lo hay, hacer los cambios con **[B]** y no con `ALTER SYSTEM`/`ALTER DATABASE`: el broker controla el estado y los parámetros de transporte.
- **[B]** Conectar sin contraseña en la línea: `dgmgrl`, luego `CONNECT sysdg@<servicio>;` (la pide).
- **[B]** `SHOW CONFIGURATION;` y `SHOW FAST_START FAILOVER;`. Con fast-start failover activo, switchover y failover quedan restringidos a su target.
- **[B]** `SHOW CONFIGURATION` muestra la salud de la última evaluación (cada minuto); `SHOW CONFIGURATION VERBOSE` fuerza una nueva.

## Estado y lag

**Diagnóstico**
```sql
-- [S]
SELECT name, value, datum_time, time_computed FROM v$dataguard_stats;
SELECT role, thread#, sequence#, action FROM v$dataguard_process;
SELECT message FROM v$dataguard_status;
SELECT * FROM v$standby_event_histogram WHERE name = 'apply lag';
-- [P]
SELECT dest_id, status, gap_status, error FROM v$archive_dest_status
 WHERE status <> 'INACTIVE';
```
```
-- [B];
SHOW CONFIGURATION LAG;
SHOW DATABASE VERBOSE '<db_unique_name>';
```

**Interpretación**
- `transport lag`: redo que aún no llegó (riesgo de pérdida). `apply lag`: redo sin aplicar (afecta RTO y consultas).
- `datum_time` congelado, o más de 30 s detrás de `time_computed`: la métrica está obsoleta; sospechar corte de comunicación, no "lag cero".
- Transport lag alto: red, destino o primaria. Apply lag alto con transport lag bajo: apply detenido, `DELAY` configurado o standby lenta.
- `v$managed_standby` está obsoleta; usar `v$dataguard_process`.

**Acción** ninguna; seguir en la sección del síntoma. **Verificación** repetir la consulta y comprobar que `datum_time` avanza. **Rollback** no aplica (solo lectura).

## Gap de archivelogs

**Diagnóstico**
```sql
-- [S] muestra solo el gap que hoy bloquea el apply
SELECT thread#, low_sequence#, high_sequence# FROM v$archive_gap;
SELECT thread#, MAX(sequence#) FROM v$archived_log GROUP BY thread#;
-- [P] ubicar los archivos (DEST_ID del destino local)
SELECT name FROM v$archived_log
 WHERE thread# = <t> AND dest_id = 1 AND sequence# BETWEEN <bajo> AND <alto>;
```

**Interpretación** Data Guard resuelve gaps solo (vía `FAL_SERVER`) al recuperar la comunicación. Si persiste, revisar destino, `FAL_SERVER` **[S]** y si los archivos siguen existiendo en la primaria.

**Acción** — ⚠️ modifica el control file de la standby. Copiar los archivos y registrarlos **[S]**:
```sql
ALTER DATABASE REGISTER LOGFILE '<ruta_en_standby>';
```
Si los archivelogs ya no existen o el atraso es enorme — ⚠️ reescribe la standby (reinicia la instancia, refresca el control file, restaura y recupera por red): detener apply y ejecutar en **[S]** desde RMAN:
```
RECOVER STANDBY DATABASE FROM SERVICE <servicio_primaria>;
```

**Verificación** repetir `v$archive_gap` hasta que no devuelva filas; luego revisar lag.

**Rollback** `REGISTER LOGFILE`: no hace falta revertirlo (no altera datos). `RECOVER STANDBY DATABASE`: **no hay rollback**; la salida ante fallo es repetirlo o recrear la standby.
**Prevención [P]** (RMAN): `CONFIGURE ARCHIVELOG DELETION POLICY TO APPLIED ON ALL STANDBY;` evita borrar lo que la standby no aplicó. ⚠️ Puede llenar la FRA si la standby queda caída. Rollback: reconfigurar la política anterior (anotarla antes).

## Errores de transporte

**Diagnóstico**
```sql
-- [P]
SELECT dest_id, dest_name, status, destination, error, srl FROM v$archive_dest_status;
SELECT dest_id, MAX(duration) FROM v$redo_dest_resp_histogram GROUP BY dest_id;
-- [P] y [S]
SHOW PARAMETER log_archive_config
SHOW PARAMETER log_archive_dest_2
SHOW PARAMETER compatible
```
**[B]** `VALIDATE NETWORK CONFIGURATION FOR ALL;` y `VALIDATE STATIC CONNECT IDENTIFIER FOR ALL;`. Revisar además `alert.log` en ambos lados.

**Interpretación**
- `status` distinto de `VALID` y `error` con texto: ese es el punto de partida. `ORA-12541`: no hay listener en el destino.
- Autenticación: con password file, la standby necesita copia vigente del de la primaria (desde 12.2 se propaga solo, salvo far sync).
- `COMPATIBLE` distinto entre bases puede impedir el transporte.
- `v$redo_dest_resp_histogram` (solo SYNC): tiempos cercanos a `NET_TIMEOUT` indican red o I/O lento en el destino.
- `srl = NO`: faltan standby redo logs.

**Acción** corregir listener, red, password file o wallet. Después, ⚠️ reintentar el destino **[P]** (sin broker):
```sql
ALTER SYSTEM SET log_archive_dest_state_2=DEFER SCOPE=BOTH;
ALTER SYSTEM SET log_archive_dest_state_2=ENABLE SCOPE=BOTH;
ALTER SYSTEM SWITCH LOGFILE;
```
Con broker **[B]**: `EDIT DATABASE '<primaria>' SET STATE='TRANSPORT-OFF';` y luego `'TRANSPORT-ON'`. ⚠️ `TRANSPORT-OFF` corta el envío a **todas** las standby; en protección máxima puede comprometer la primaria.

**Verificación** `status = VALID`, `gap_status` sin gap, lag bajando.

**Rollback** volver a `ENABLE` / `TRANSPORT-ON`; no dejar el destino diferido (deja la primaria sin protección).

## Errores de apply

**Diagnóstico** **[S]** `v$dataguard_process` (¿hay proceso de recovery?), `v$dataguard_status`, `alert.log`, `SHOW PARAMETER standby_file_management`, `v$pdbs.recovery_status`. **[B]** `SHOW DATABASE '<standby>';` (estado previsto `APPLY-ON`/`APPLY-OFF`).

**Interpretación**
- Sin proceso de recovery: apply detenido.
- `ORA-01157`/`ORA-01110`: datafile no encontrado, típico tras renombrar en la primaria (no se propaga) o rutas sin convertir.
- `STANDBY_FILE_MANAGEMENT=MANUAL`: los datafiles nuevos no se crean solos.
- `ORA-752` u `ORA-600 [3020]`: posible lost write. No forzar nada; consultar My Oracle Support.
- Cargas `NOLOGGING` en la primaria dejan bloques inválidos en la standby: ver "Recovering After the NOLOGGING Clause Is Specified".

**Acción** — ⚠️ cambia el estado de apply **[S]**, sin broker:
```sql
ALTER DATABASE RECOVER MANAGED STANDBY DATABASE DISCONNECT;
```
Para detenerlo:
```sql
ALTER DATABASE RECOVER MANAGED STANDBY DATABASE CANCEL;
```
Solo si hay que ignorar el retardo configurado:
```sql
ALTER DATABASE RECOVER MANAGED STANDBY DATABASE NODELAY;
```
Con broker **[B]**: `EDIT DATABASE '<standby>' SET STATE='APPLY-ON';` (o `'APPLY-OFF'`).

⚠️ `NODELAY` elimina la ventana de protección ante errores lógicos: lo aplicado no se deshace sin Flashback Database.

**Verificación** aparece actividad de recovery en `v$dataguard_process` y baja el apply lag.

**Rollback** iniciar/detener son inversos. `NODELAY`: **no hay rollback** del redo ya aplicado.

## Modos de protección

| Modo | Transporte mínimo | Si no hay standby sincronizada |
| --- | --- | --- |
| Maximum Performance (defecto) | `ASYNC` | sin efecto en la primaria |
| Maximum Availability | `SYNC` `AFFIRM` o `NOAFFIRM` (FASTSYNC) | degrada y sigue operando |
| Maximum Protection | `SYNC` `AFFIRM` | **la primaria se apaga** |

**Diagnóstico** **[P]** `SELECT protection_mode, protection_level FROM v$database;` y comparar `v$log` **[P]** con `v$standby_log` **[S]** (`SELECT group#, bytes`).

**Interpretación** `protection_level` por debajo de `protection_mode`: la protección configurada no se cumple ahora. Los standby redo logs deben ser al menos tan grandes como el mayor online redo log y, por thread, un grupo más que los online.

**Acción** — ⚠️ `SYNC` añade latencia a cada commit; medir la red antes. Protección máxima: exigir al menos dos standby.
```sql
-- [P] sin broker (a MAXIMIZE PROTECTION solo desde AVAILABILITY y con standby sincronizada)
ALTER DATABASE SET STANDBY DATABASE TO MAXIMIZE {PERFORMANCE | AVAILABILITY | PROTECTION};
```
```
-- [B];
EDIT DATABASE '<standby>' SET PROPERTY 'LogXptMode'='SYNC';
EDIT CONFIGURATION SET PROTECTION MODE AS MAXAVAILABILITY;
```

**Verificación** `protection_mode` y `protection_level` coinciden. **Rollback** volver al modo anterior y restaurar `LogXptMode` (anotar ambos antes).

## Switchover (planificado, sin pérdida de datos)

**Diagnóstico**
```
-- [B];
SHOW CONFIGURATION;
VALIDATE DATABASE VERBOSE '<standby>';
```
```sql
-- [P] sin broker
SELECT status, gap_status FROM v$archive_dest_status WHERE dest_id = 2;
SELECT switchover_status FROM v$database;
-- solo verifica
ALTER DATABASE SWITCHOVER TO <standby> VERIFY;
```

**Interpretación** exigir destino `VALID`, sin gap y apply activo. `switchover_status`: `TO STANDBY` o `SESSIONS ACTIVE`. `ORA-16470`: apply detenido en el target. `ORA-16475`: apto con advertencias (ver `alert.log`). Revisar también tempfiles en la standby, retardo de apply y que el destino de redo de vuelta esté definido en la standby.

**Acción** — ⚠️ interrumpe el servicio. Pedir confirmación, ventana y, si es posible, Flashback Database activo en ambas.
```
-- [B];
SWITCHOVER TO '<standby>';
```
```sql
-- [P] sin broker
ALTER DATABASE SWITCHOVER TO <standby>;
-- nueva primaria
ALTER DATABASE OPEN;
-- nueva standby
STARTUP MOUNT;
-- nueva standby
ALTER DATABASE RECOVER MANAGED STANDBY DATABASE DISCONNECT;
```
Si falla: `SELECT database_role FROM v$database;` en ambas (montadas). Original primaria: corregir y repetir. Ambas standby: ⚠️ `ALTER DATABASE SWITCHOVER TO <db> FORCE;` sobre la que deba ser primaria (con `ORA-16473`, iniciar apply antes). Si DGMGRL no puede reiniciar instancias, hacer `SHUTDOWN`/`STARTUP MOUNT` a mano.

**Verificación** roles invertidos, `SHOW CONFIGURATION;` sin errores, transporte y apply al día, servicios apuntando a la nueva primaria.

**Rollback** switchover en sentido inverso.

## Failover (la primaria está perdida)

**Diagnóstico** confirmar que la primaria no es recuperable en plazo. **[S]** `v$dataguard_stats` (anotar lag y `datum_time`), `v$archive_gap`. **[B]** `SHOW CONFIGURATION;`.

**Interpretación** el lag estima la pérdida de datos. Con gap sin resolver habrá pérdida.

**Acción** — ⚠️ puede perder datos; requiere confirmación explícita del responsable. Apagar la primaria original si tiene instancias activas (evitar dos primarias).

Si la primaria se puede montar, enviar antes el redo pendiente **[P]** (permite cero pérdida) con apply activo en el target: `ALTER SYSTEM FLUSH REDO TO <standby>;`
```
-- [B] conectado a la standby destino: completo, aplica todo lo recibido;
FAILOVER TO '<standby>';
```
⚠️ Solo si el completo falla (descarta redo sin aplicar):
```
FAILOVER TO '<standby>' IMMEDIATE;
```
```sql
-- [S] sin broker: registrar antes los archivelogs disponibles
ALTER DATABASE RECOVER MANAGED STANDBY DATABASE CANCEL;
ALTER DATABASE FAILOVER TO <standby>;
ALTER DATABASE OPEN;
```
Standby en Maximum Protection: antes, `ALTER DATABASE SET STANDBY DATABASE TO MAXIMIZE PERFORMANCE;` **[S]**.

Último recurso (p. ej. `ORA-16472`, pérdida detectada) — ⚠️ pérdida de datos aceptada: `ALTER DATABASE ACTIVATE PHYSICAL STANDBY DATABASE;` **[S]**.

**Verificación** `database_role = PRIMARY`, `open_mode` de escritura, aplicaciones conectadas. Hacer backup completo de la nueva primaria y reanudar apply en las demás standby.

**Rollback** **no hay**: el redo perdido no vuelve. La primaria antigua solo regresa como standby (reinstate) o recreada.

## Reinstate de la primaria antigua

**Diagnóstico** Flashback Database debía estar activo en la primaria antigua **antes** del failover (con broker, también en el target). **[B]** `SHOW CONFIGURATION;`. **[P nueva]** `SELECT standby_became_primary_scn FROM v$database;`

**Interpretación** sin flashback o sin logs suficientes: recrear la standby.

**Acción** — ⚠️ descarta en la base antigua todo lo posterior al SCN del failover. Si tenía transacciones que no llegaron, extraerlas o respaldar antes.
```
-- [B] arrancar la antigua en MOUNT y ejecutar desde otra base;
REINSTATE DATABASE '<antigua>';
```
```sql
-- sin broker, en la primaria antigua
SHUTDOWN IMMEDIATE;
STARTUP MOUNT;
FLASHBACK DATABASE TO SCN <standby_became_primary_scn>;
ALTER DATABASE CONVERT TO PHYSICAL STANDBY;
-- [P nueva]
ALTER SYSTEM SET log_archive_dest_state_2=ENABLE;
ALTER SYSTEM SWITCH LOGFILE;
-- nueva standby
ALTER DATABASE RECOVER MANAGED STANDBY DATABASE DISCONNECT;
```
El apply se detiene al encontrar el redo del cambio de rol; reiniciarlo hasta superar ese SCN.

**Verificación** rol `PHYSICAL STANDBY`, lag en descenso. **Rollback** **no hay**; si falla a mitad, recrear la standby.

## Snapshot standby

**Diagnóstico** **[S]** `SELECT database_role FROM v$database;`, estado de Flashback Database (consulta base de las instrucciones) y confirmar fast recovery area (`SHOW PARAMETER db_recovery_file_dest`).

**Interpretación** recibe redo pero no lo aplica: sube el RTO y consume FRA. No puede ser destino de switchover/failover sin reconvertir, ni ser la única standby en Maximum Protection.

**Acción** — ⚠️ degrada la capacidad de DR.
```
-- [B] requiere Flashback Database;
CONVERT DATABASE '<standby>' TO SNAPSHOT STANDBY;
```

Para volver, con broker:

```
CONVERT DATABASE '<standby>' TO PHYSICAL STANDBY;
```
```sql
-- [S] sin broker: detener apply y dejar montada
ALTER DATABASE CONVERT TO SNAPSHOT STANDBY;
ALTER DATABASE OPEN READ WRITE;
```

Para volver, sin broker (RAC: una sola instancia; reiniciar a `MOUNT`):

```sql
ALTER DATABASE CONVERT TO PHYSICAL STANDBY;
```
Tras volver, iniciar apply.

**Verificación** `database_role` esperado y, al volver, lag en cero. **Rollback** convertir a physical standby (⚠️ **pierde todos los cambios locales**). Operaciones que Flashback no puede revertir impiden volver: habría que recrearla.

## Creación de una standby física

**Diagnóstico [P]** `v$database`, `v$log`, `v$thread`, `SHOW PARAMETER db_unique_name`, `log_archive_config`, `remote_login_passwordfile`, `compatible`.

**Interpretación** requisitos: `ARCHIVELOG`, `DB_UNIQUE_NAME` único por base, mismo `DB_NAME` y `COMPATIBLE`, password file (o SSL), wallet TDE copiada si hay cifrado.

**Acción** — ⚠️ cambia la primaria; `FORCE LOGGING` puede encarecer cargas y pasar a `ARCHIVELOG` exige reinicio.

1. **[P]** `ALTER DATABASE FORCE LOGGING;` y, si falta, `ALTER DATABASE ARCHIVELOG;` con la base en `MOUNT`.
2. **[P]** y **[S]** crear standby redo logs (un grupo más que los online, por thread): `ALTER DATABASE ADD STANDBY LOGFILE THREAD 1 SIZE <n>M;`
3. **[P]** parámetros: `LOG_ARCHIVE_CONFIG='DG_CONFIG=(<p>,<s>)'`, `LOG_ARCHIVE_DEST_2='SERVICE=<s> ASYNC VALID_FOR=(ONLINE_LOGFILES,PRIMARY_ROLE) DB_UNIQUE_NAME=<s>'` y, para el rol standby, `FAL_SERVER`, `STANDBY_FILE_MANAGEMENT=AUTO`, `DB_FILE_NAME_CONVERT`, `LOG_FILE_NAME_CONVERT`.
4. Oracle Net: listener y nombres de servicio en ambos lados; copiar password file (y wallet). Con broker sin Clusterware/Restart, registrar el servicio estático `<db_unique_name>_DGMGRL.<db_domain>`.
5. Instancia standby arrancada con parámetros propios; desde RMAN (target = primaria, auxiliary = standby): `DUPLICATE TARGET DATABASE FOR STANDBY FROM ACTIVE DATABASE DORECOVER;` ⚠️ sobrescribe el password file de la instancia auxiliar y carga la primaria y la red.
6. **[S]** iniciar apply.
7. Opcional **[B]** (con `dg_broker_start=TRUE` en ambas):
```
CREATE CONFIGURATION '<nombre>' AS PRIMARY DATABASE IS '<p>' CONNECT IDENTIFIER IS <servicio_p>;
ADD DATABASE '<s>' AS CONNECT IDENTIFIER IS <servicio_s>;
ENABLE CONFIGURATION;
```
Para poder hacer reinstate, activar flashback en ambas (⚠️ consume FRA): `ALTER SYSTEM SET db_recovery_file_dest_size=<size>;` y `ALTER DATABASE FLASHBACK ON;`. En la standby, detener antes el apply (`ALTER DATABASE RECOVER MANAGED STANDBY DATABASE CANCEL;`), activar y reanudarlo (`... DISCONNECT;`). Con broker, usa `EDIT DATABASE '<s>' SET STATE='APPLY-OFF';` y después `'APPLY-ON'`.

**Verificación** `v$dataguard_process` en **[S]**, destino `VALID` en **[P]**, `SHOW CONFIGURATION;` sin errores.

**Rollback** la standby nueva se descarta sin afectar datos de la primaria: **[B]** `REMOVE DATABASE '<s>';` (`REMOVE CONFIGURATION PRESERVE DESTINATIONS;` solo si el broker se creó para esta standby; sin la cláusula borra `LOG_ARCHIVE_DEST_n` y `LOG_ARCHIVE_CONFIG`; no funciona con fast-start failover activo) y **[P]** `log_archive_dest_state_2=DEFER`, restaurando los parámetros guardados antes. `FORCE LOGGING`, `ARCHIVELOG` y standby redo logs pueden conservarse; su reversión no está cubierta por las fuentes de este módulo.

## Referencias

- *Oracle Data Guard Concepts and Administration*, 19c, E96244-04: cap. 3 (standby física), 6 (modos), 7 (transporte y gap), 8 (apply), 9 (cambios de rol), 10 (gestión y snapshot), 12 (RMAN), 15 (escenarios, reinstate), apéndice E (`DUPLICATE`).
- *Oracle Data Guard Broker*, 19c, E96245-04: cap. 2 (requisitos), 4 (gestión), 5 (fast-start failover), 6 (escenarios), 7 (comandos DGMGRL), 8 (propiedades).
