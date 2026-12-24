# Multitenant 19c: CDB y PDB
## Alcance y cuándo cargar
Cargar ante una PDB que no abre, queda en `RESTRICTED` o muestra violaciones; al abrir, cerrar, crear, clonar, mover o eliminar PDB; y ante problemas de servicios, usuarios, recursos o recuperación por PDB.

Fuera: contenedores de aplicación, proxy PDB, snapshot carousel, lockdown profiles, flotas de CDB y detalle de RMAN o Data Guard.

## Antes de actuar
Complementa las comprobaciones de las instrucciones base. Desde `CDB$ROOT`:
```sql
SHOW CON_NAME
SELECT name, open_mode, restricted, open_time FROM v$pdbs;
SELECT pdb_id, pdb_name, status FROM dba_pdbs ORDER BY pdb_id;
SELECT * FROM dba_pdb_saved_states;
SELECT property_name, property_value FROM database_properties
 WHERE property_name = 'LOCAL_UNDO_ENABLED';
```
- El modo de apertura es por instancia: en RAC, repetir en cada una.
- `LOCAL_UNDO_ENABLED` = `TRUE` indica undo local. Condiciona el clonado en caliente, la reubicación y la forma del PITR.
- En Data Guard, revisar antes cómo llegarán los datafiles a la standby (ver crear/clonar y plug).

## PDB abre en RESTRICTED o con violaciones

**Diagnóstico**
```sql
SELECT name, open_mode, restricted FROM v$pdbs;
SELECT * FROM pdb_plug_in_violations;
```
Revisar además el `alert.log`.

**Interpretación**
- Al abrir, Oracle comprueba la compatibilidad de la PDB con la CDB.
- *Warning*: queda en el `alert.log` y la PDB abre normalmente.
- *Error*: la PDB abre, pero solo admite usuarios con `RESTRICTED SESSION`. Para las aplicaciones es una caída.
- `RESTRICTED` también puede deberse a una apertura restringida intencional: confirmar antes de tocar.

**Acción:** Corregir la causa de cada violación de error. Diferencias de versión o parche suelen resolverse con upgrade o `datapatch`; no ejecutarlos sin plan y respaldo. Después, cerrar y reabrir la PDB.

> Advertencia: cerrar la PDB corta sus sesiones y revierte sus transacciones.

**Verificación:** `restricted` = `NO` en `v$pdbs`, sin violaciones de error pendientes y conexión real por el servicio de la aplicación.

**Rollback:** Reabrir no deshace nada. Los cambios de `datapatch` o upgrade tienen su propio procedimiento de reversa: definirlo antes.

## Abrir, cerrar y guardar el estado

**Diagnóstico:** `v$pdbs`, `dba_pdb_saved_states` y, en RAC, el estado de los servicios con `srvctl status service`.

**Interpretación**
- `MOUNTED`: sin acceso a datos para las aplicaciones.
- Sin estado guardado, o con `DISCARD STATE`, la PDB queda `MOUNTED` al reiniciar la CDB.
- `SAVE STATE` conserva el modo que tenga en ese momento, también si es `MOUNTED`.
- En una physical standby el modo de apertura por defecto es solo lectura. Abrirla con redo apply activo requiere licencia Active Data Guard.

**Acción**
```sql
ALTER PLUGGABLE DATABASE <pdb> OPEN READ WRITE;
```

Para cerrarla (⚠️ corta sus sesiones; pedir confirmación):

```sql
ALTER PLUGGABLE DATABASE <pdb> CLOSE IMMEDIATE;
```

Para conservar el modo actual en el próximo arranque:

```sql
ALTER PLUGGABLE DATABASE <pdb> SAVE STATE;
```

Para descartar el estado guardado:

```sql
ALTER PLUGGABLE DATABASE <pdb> DISCARD STATE;
```

- `CLOSE IMMEDIATE` equivale a `SHUTDOWN IMMEDIATE` para la PDB.
- `OPEN ... FORCE` cambia el modo de una PDB ya abierta; con `RESTRICTED` termina sesiones. Pedir confirmación.
- `CLOSE ABORT` no hace checkpoint y puede exigir recuperación de la PDB al abrir. Último recurso, con confirmación.
- En RAC, `SAVE STATE` y `DISCARD STATE` afectan solo a la instancia actual, aunque se indiquen varias con `INSTANCES`. Repetir en cada instancia.
- En RAC, administrar las PDB mediante servicios (`srvctl start service`); detener el servicio no cierra la PDB.

**Verificación:** `v$pdbs` en cada instancia y `dba_pdb_saved_states`. No dar por probado el arranque automático sin un reinicio real en ventana.

**Rollback:** Volver al modo anterior (`OPEN` o `CLOSE IMMEDIATE`) y restaurar el estado guardado previo. Las sesiones y transacciones cortadas no se recuperan.

## Crear una PDB o clonarla

**Diagnóstico**
- Espacio en destino, destino de archivos (`FILE_NAME_CONVERT`, `CREATE_FILE_DEST` u OMF) y límite `MAX_PDBS`.
- Clonado: la PDB origen no puede estar cerrada. Sin undo local o sin `ARCHIVELOG`, debe estar `OPEN READ ONLY`.
- Clonado remoto: database link, mismo endianness, opciones instaladas y juegos de caracteres compatibles; conservar los archived logs generados durante la copia.
- Data Guard: en la standby, `STANDBY_PDB_SOURCE_FILE_DBLINK` para clonado remoto (copia sola únicamente si el origen está en solo lectura); si no, copiar los datafiles.

**Interpretación:** Superar las PDB incluidas en la edición requiere la opción Multitenant. Confirmar la licencia contra el contrato y el manual de licenciamiento antes de crear.

**Acción**
> Advertencia: consume almacenamiento e I/O del origen y del destino; planificar ventana.
```sql
CREATE PLUGGABLE DATABASE <pdb> ADMIN USER <admin> IDENTIFIED BY <ingreso_seguro>;
CREATE PLUGGABLE DATABASE <clon> FROM <origen>;
CREATE PLUGGABLE DATABASE <clon> FROM <origen>@<dblink>;
ALTER PLUGGABLE DATABASE <pdb_nueva> OPEN READ WRITE;
```
Añadir las cláusulas de rutas y `STORAGE` que apliquen. La primera apertura debe ser `READ WRITE`. Respaldar la PDB nueva: sin respaldo no es recuperable.

Refreshable clone: se crea con `REFRESH MODE MANUAL` o `EVERY <n> MINUTES`; el origen exige `ARCHIVELOG` y undo local, y el refresco manual se hace con la PDB cerrada (`ALTER PLUGGABLE DATABASE REFRESH` desde la propia PDB). Pasarla a `REFRESH MODE NONE` es irreversible.

**Verificación:** `status` = `NORMAL` en `dba_pdbs`, sin violaciones, servicio disponible. Tras un clonado, revisar cuentas comunes que hayan quedado bloqueadas o sin privilegios.

**Rollback:** Cerrar (en RAC, `ALTER PLUGGABLE DATABASE <pdb_nueva> CLOSE IMMEDIATE INSTANCES=ALL;`) y `DROP PLUGGABLE DATABASE <pdb_nueva> INCLUDING DATAFILES`, confirmando nombre. Una PDB en estado `UNUSABLE` solo admite `DROP`; revisar la causa en el `alert.log`.

## Unplug de una PDB

**Diagnóstico:** PDB abierta alguna vez; anotar datafiles, usuarios comunes, servicios y estado guardado. Si usa TDE, seguir además la guía de Advanced Security.

**Interpretación:** Unplug deja la PDB inutilizable hasta conectarla a una CDB. Un archivo `.xml` solo lleva metadatos (los datafiles deben quedar accesibles); un `.pdb` es un archivo comprimido que incluye los datafiles.

**Acción**
> Advertencia: corta el servicio de la PDB. Respaldar antes. Se ejecuta con `SYSDBA` o `SYSOPER`, desde la root.
```sql
ALTER PLUGGABLE DATABASE <pdb> CLOSE IMMEDIATE;
ALTER PLUGGABLE DATABASE <pdb> UNPLUG INTO '<ruta>/<pdb>.xml';
```
En RAC, cerrar en todas las instancias antes.

**Verificación:** Existe el archivo generado, es legible y los datafiles están íntegros en su ubicación.

**Rollback:** No se puede reabrir en el sitio: lo único permitido sobre una PDB desconectada es el `DROP`. Para volver, `DROP PLUGGABLE DATABASE <pdb> KEEP DATAFILES` y reconectarla: `CREATE PLUGGABLE DATABASE <pdb> USING '<ruta>/<pdb>.xml' NOCOPY TEMPFILE REUSE;`.

## Plug de una PDB o de un non-CDB

**Diagnóstico:** Describir el origen (si aún no está desconectado) y comprobar compatibilidad en la CDB destino:
```sql
EXEC DBMS_PDB.DESCRIBE(pdb_descr_file => '<ruta>/<pdb>.xml', pdb_name => '<pdb>')

SET SERVEROUTPUT ON
BEGIN
  IF DBMS_PDB.CHECK_PLUG_COMPATIBILITY(pdb_descr_file => '<ruta>/<pdb>.xml',
                                       pdb_name       => '<pdb>') THEN
    DBMS_OUTPUT.PUT_LINE('YES');
  ELSE
    DBMS_OUTPUT.PUT_LINE('NO');
  END IF;
END;
/
```
`DESCRIBE` escribe un archivo. En un non-CDB, omitir `pdb_name`.

**Conversión de un non-CDB** (⚠️ **parada del origen** desde el primer `SHUTDOWN`; confirmar ventana y respaldo). En el non-CDB:
```sql
SHUTDOWN IMMEDIATE
STARTUP MOUNT
ALTER DATABASE OPEN READ ONLY;
EXEC DBMS_PDB.DESCRIBE(pdb_descr_file => '<ruta>/<pdb>.xml')
```
Comprobar la compatibilidad en la CDB destino (bloque anterior) y, con `YES`, `SHUTDOWN IMMEDIATE` en el non-CDB. Luego plug, `noncdb_to_pdb.sql` y primera apertura, en ese orden. Con `NO`, o para volver atrás antes del plug: `SHUTDOWN IMMEDIATE` y `STARTUP` en el non-CDB.

**Interpretación:** Con `NO`, leer `pdb_plug_in_violations` y corregir antes. Si falta el XML o está dañado, `DBMS_PDB.RECOVER` lo genera desde los datafiles.

**Acción**
> Advertencia: según la cláusula elegida (`COPY` u otra), Oracle puede usar o mover los datafiles originales. Respaldar y conservar una copia.
```sql
CREATE PLUGGABLE DATABASE <pdb> USING '<ruta>/<pdb>.xml'
  COPY FILE_NAME_CONVERT = ('<ruta_origen>', '<ruta_destino>');
```
Solo non-CDB, antes de la primera apertura:
```sql
ALTER SESSION SET CONTAINER = <pdb>;
@$ORACLE_HOME/rdbms/admin/noncdb_to_pdb.sql
```
Primera apertura:
```sql
ALTER PLUGGABLE DATABASE <pdb> OPEN READ WRITE;
```
- Data Guard: en la standby, `STANDBY_PDB_SOURCE_FILE_DIRECTORY` apuntando a los datafiles; si no los encuentra, copiarlos y reiniciar redo apply.
- Respaldos previos (preplugin): en non-CDB ejecutar `DBMS_PDB.EXPORTRMANBACKUP` antes; unplug los exporta solo.

**Verificación:** `status` = `NORMAL`, sin violaciones de error, respaldo nuevo tomado.

**Rollback:** `DROP PLUGGABLE DATABASE` de la PDB nueva. Con `COPY`, el origen queda intacto. `noncdb_to_pdb.sql` no se deshace: volver exige la copia o el respaldo del origen.

## Reubicar una PDB (RELOCATE)

**Diagnóstico:** Undo local, database link hacia el origen y cómo se redirigirán las conexiones (listener compartido o registro cruzado).

**Interpretación:** El origen sigue en `READ WRITE` durante la copia. Al abrir el destino se terminan las sesiones y se cierra el origen.

**Acción**
> Advertencia: hay un corte de sesiones al abrir el destino. Respaldar el origen y definir la ventana.
```sql
CREATE PLUGGABLE DATABASE <pdb> FROM <pdb>@<dblink> RELOCATE;
ALTER PLUGGABLE DATABASE <pdb> OPEN;
```
`AVAILABILITY MAX` sirve para redirigir conexiones entre listeners distintos; revisar sus requisitos en el capítulo 8.

**Verificación:** PDB `NORMAL` en destino y aplicaciones conectando al nuevo servicio.

**Rollback:** Tras abrir el destino no hay reversa simple: hay que reubicar en sentido inverso o restaurar desde respaldo.

## Eliminar una PDB

**Diagnóstico:** Confirmar CDB, nombre, `v$pdbs`, respaldo válido y que nadie use sus servicios.

**Interpretación:** `KEEP DATAFILES` (por defecto) exige la PDB desconectada. `INCLUDING DATAFILES` borra los archivos del disco.

**Acción**
> Advertencia: destructivo. Pedir confirmación explícita.
```sql
-- RAC; sin RAC, omitir INSTANCES
ALTER PLUGGABLE DATABASE <pdb> CLOSE IMMEDIATE INSTANCES=ALL;
DROP PLUGGABLE DATABASE <pdb> INCLUDING DATAFILES;
```

**Verificación:** La PDB ya no aparece en `dba_pdbs`. Los archived logs y respaldos asociados no se eliminan.

**Rollback:** Con `INCLUDING DATAFILES` no hay rollback directo; solo restauración desde respaldo, que debe estar probada antes. Con `KEEP DATAFILES`, reconectar con el XML.

## Servicios de PDB

**Diagnóstico**
```sql
SELECT name, pdb FROM v$services ORDER BY pdb, name;
SELECT pdb, network_name, con_id FROM cdb_services WHERE pdb IS NOT NULL;
```
Con `srvctl config service` y `srvctl status service` en entornos con Clusterware u Oracle Restart.

**Interpretación:** Cada PDB nueva tiene un servicio por defecto con su nombre. Las aplicaciones deben usar un servicio propio. Si hay Clusterware u Oracle Restart, no usar `DBMS_SERVICE`: usar `srvctl`.

**Acción**
> Advertencia: detener, modificar o eliminar un servicio afecta conexiones de la aplicación.
```bash
srvctl add service -db <db_unique_name> -service <servicio> -pdb <pdb>
srvctl start service -db <db_unique_name> -service <servicio>
```
Sin Clusterware, desde la PDB: `DBMS_SERVICE.CREATE_SERVICE` y `DBMS_SERVICE.START_SERVICE`.

**Verificación:** Servicio en `v$services` asociado a la PDB correcta y conexión de prueba.

**Rollback:** `srvctl stop service` y `srvctl remove service`, o `DBMS_SERVICE.STOP_SERVICE` y `DBMS_SERVICE.DELETE_SERVICE`. Anotar la configuración antes de modificar o eliminar uno existente.

## Usuarios comunes y locales

**Diagnóstico**
```sql
SHOW CON_NAME
SELECT con_id, username FROM cdb_users WHERE common = 'YES' ORDER BY username, con_id;
```

**Interpretación**
- La consulta incluye los usuarios comunes de Oracle y omite las PDB cerradas.
- Usuario común: se crea en la root, con prefijo de `COMMON_USER_PREFIX` (`C##` por defecto).
- Usuario local: solo existe en su PDB y no puede usar ese prefijo.
- `GRANT` sin cláusula es `CONTAINER=CURRENT`; `CONTAINER=ALL` otorga en todas las PDB, presentes y futuras.
- Tras plug o clonado, una cuenta común inexistente en destino queda bloqueada (si tiene objetos) o se elimina.

**Acción**
> Advertencia: `CONTAINER=ALL` amplía el acceso a toda la CDB. Aplicar mínimo privilegio y no escribir contraseñas en scripts.
```sql
CREATE USER c##<nombre> IDENTIFIED BY <ingreso_seguro> CONTAINER=ALL;
GRANT CREATE SESSION TO c##<nombre> CONTAINER=CURRENT;
```
Para una cuenta bloqueada tras plug: cerrar la PDB, crear en la root el usuario común del mismo nombre, abrir en `READ WRITE` y desbloquear.

**Verificación:** Conexión con la cuenta en cada contenedor previsto, y solo en esos.

**Rollback:** `REVOKE` con la misma cláusula `CONTAINER`. Para un usuario recién creado y sin objetos, `DROP USER`; `CASCADE` es destructivo y sin reversa directa.

## Recursos entre PDB

**Diagnóstico**
```sql
SELECT r.con_id, p.pdb_name, r.cpu_utilization_limit, r.avg_cpu_utilization
  FROM v$rsrcpdbmetric r, cdb_pdbs p
 WHERE r.con_id = p.con_id;
SELECT * FROM dba_cdb_rsrc_plan_directives ORDER BY plan;
```
`v$rsrcpdbmetric` ofrece además `cpu_consumed_time`, `cpu_time_wait`, `avg_running_sessions` y `avg_waiting_sessions`.

**Interpretación**
- Espera de CPU sostenida con límite bajo indica restricción por plan, no falta de CPU en el host.
- El plan de CDB reparte con `shares` y limita con `utilization_limit` y `parallel_server_limit`.
- Límites por parámetro en la PDB: `CPU_COUNT`, `SGA_TARGET`, `SGA_MIN_SIZE`, `PGA_AGGREGATE_TARGET`, `PGA_AGGREGATE_LIMIT`, `MAX_IOPS`, `MAX_MBPS`.
- La suma de `SGA_MIN_SIZE` de las PDB no debe superar el 50 % del `SGA_TARGET` de la root.

**Acción**
> Advertencia: afecta el reparto entre todas las PDB. Anotar valor y plan actuales antes.

Parámetro, con la PDB como contenedor actual:
```sql
ALTER SYSTEM SET MAX_IOPS = <n> SCOPE = BOTH;
```
Directiva del plan de CDB, desde la root:
```sql
EXEC DBMS_RESOURCE_MANAGER.CREATE_PENDING_AREA();
BEGIN
  DBMS_RESOURCE_MANAGER.UPDATE_CDB_PLAN_DIRECTIVE(
    plan => '<plan>', pluggable_database => '<pdb>',
    new_shares => <n>, new_utilization_limit => <pct>);
END;
/
EXEC DBMS_RESOURCE_MANAGER.VALIDATE_PENDING_AREA();
EXEC DBMS_RESOURCE_MANAGER.SUBMIT_PENDING_AREA();
```
Activar un plan: `ALTER SYSTEM SET RESOURCE_MANAGER_PLAN = '<plan>';`. Para crear plan o directivas: `CREATE_CDB_PLAN` y `CREATE_CDB_PLAN_DIRECTIVE`.

**Verificación:** Directiva en `dba_cdb_rsrc_plan_directives` y métricas de `v$rsrcpdbmetric` bajo carga.

**Rollback:** Repetir con los valores anteriores y restaurar el `RESOURCE_MANAGER_PLAN` previo.

## Respaldo y recuperación puntual de PDB

**Diagnóstico:** Comprobar `ARCHIVELOG`, undo local, respaldos existentes, el punto objetivo (hora, SCN o restore point) y si hay standby. Revisar reporte y validación de respaldos según el módulo de respaldo.

**Interpretación**
- Se puede respaldar y recuperar por PDB sin afectar a las demás abiertas.
- PITR de PDB: la PDB debe estar cerrada. Con undo local no usa instancia auxiliar; con undo compartido sí, y requiere espacio de destino (FRA o `AUXILIARY DESTINATION`).
- Cambiar el modo de undo impide hacer flashback a un punto anterior al cambio.
- Flashback de PDB (`FLASHBACK PLUGGABLE DATABASE`) es alternativa al PITR si hay flashback logs o restore point utilizable.

**Acción:** Respaldo, desde RMAN conectado a la root:
```text
BACKUP PLUGGABLE DATABASE <pdb>;
```
Antes de un cambio riesgoso, crear un restore point con `CREATE RESTORE POINT ... FOR PLUGGABLE DATABASE`. Uno garantizado no caduca y debe eliminarse explícitamente: vigilar la FRA.

> Advertencia: PITR y flashback descartan los cambios de la PDB posteriores al punto elegido. Pedir confirmación explícita. La secuencia completa (restore, recover y reapertura) se toma de *Backup and Recovery User's Guide*; no improvisarla. Ver [PITR](respaldo_recuperacion_reglas.md#recuperación-a-un-punto-en-el-tiempo-pitr). ⚠️ Con standby, puede detenerse el apply de **toda** la standby (`ORA-39874`/`ORA-39873`): planifica antes la acción en la standby descrita allí.

**Verificación:** PDB abierta sin restricción, datos validados por el responsable de la aplicación y respaldo nuevo.

**Rollback:** No hay rollback simple tras un PITR o flashback. Antes, tomar un respaldo del estado actual y confirmar que permite volver.

## Referencias
*Oracle Multitenant Administrator's Guide, 19c*, E96136-19 (noviembre 2025):
- Capítulos 1 a 5: arquitectura, contenedores, usuarios y requisitos.
- Capítulos 6 a 9: creación, clonado, reubicación y plug.
- Capítulo 11: unplug y drop.
- Capítulos 13, 15 y 19: undo, apertura, servicios, administración y vistas.
- Capítulo 20: respaldo, PITR y flashback.
- Capítulo 22: Resource Manager para PDB.

Licenciamiento: *Oracle Database Licensing Information User Manual*. RMAN: *Oracle Database Backup and Recovery User's Guide*.
