# Respaldo y recuperación (RMAN 19c)
## Alcance y cuándo cargar
Cargar ante fallos o dudas de respaldo, FRA llena, pérdida de archivos, corrupción de bloques, errores lógicos (flashback, PITR) o clonado con `DUPLICATE`. No cubre TSPITR, recuperación de tablas desde respaldo, catálogo de recuperación, nube ni la administración de Data Guard.
## Antes de actuar
Además de [instrucciones_base_oracle.md](instrucciones_base_oracle.md):
```sql
SELECT dbid, name, log_mode, flashback_on, database_role, current_scn FROM v$database;
SELECT status FROM v$instance;
SELECT * FROM v$diag_info;
```
```rman
SHOW ALL;
LIST BACKUP SUMMARY;
LIST INCARNATION;
```
- Anota el `DBID`: hace falta para restaurar spfile o controlfile desde autobackup sin catálogo.
- Antes de restaurar: conserva lo que exista (copia de controlfiles, redo y datafiles dañados) y revisa `alert.log`. No sobrescribas la única copia.
- `OPEN RESETLOGS` crea una nueva encarnación y descarta lo posterior al punto recuperado. Exige confirmación explícita, evaluar el efecto en las standby y un respaldo completo después.
- En RAC, para recuperar la base completa deja las demás instancias detenidas.
- Con respaldos cifrados, confirma que tienes keystore o contraseña antes de empezar.
- Data Recovery Advisor (`LIST FAILURE`, `ADVISE FAILURE`, `REPAIR FAILURE`, `CHANGE FAILURE`) está obsoleto en 19c; no construyas procedimientos sobre él.
## Estado y vigencia de los respaldos

**Diagnóstico**
```sql
SELECT session_key, input_type, status, start_time, end_time,
       input_bytes_per_sec, compression_ratio
FROM v$rman_backup_job_details ORDER BY session_key;
```
```rman
REPORT NEED BACKUP; REPORT UNRECOVERABLE; REPORT OBSOLETE;
```

**Interpretación**
- Revisa el `status` y la fecha del último trabajo correcto, de base y de archivelogs por separado.
- Para velocidad usa `input_bytes_per_sec`; la salida engaña con compresión.
- `REPORT UNRECOVERABLE` indica datafiles afectados por operaciones `NOLOGGING`: requieren respaldo nuevo.
- La salida de un trabajo en curso o fallido está en `v$rman_output`.

**Acción** (lanza E/S; elige ventana)
```rman
BACKUP DATABASE PLUS ARCHIVELOG;
```

**Verificación:** trabajo `COMPLETED` y `REPORT NEED BACKUP` sin pendientes. **Rollback:** no modifica la base. Consume espacio y puede volver obsoletos respaldos anteriores según la retención.
## FRA llena (ORA-19809 / ORA-19804)

**Diagnóstico**
```sql
SELECT * FROM v$recovery_file_dest;
SELECT * FROM v$recovery_area_usage;
SELECT name, scn, time, storage_size, guarantee_flashback_database FROM v$restore_point;
```
```rman
SHOW RETENTION POLICY;
REPORT OBSOLETE;
```

**Interpretación**
- Alerta de aviso con menos de 15 % recuperable y crítica con menos de 3 % (`dba_outstanding_alerts`).
- Causas típicas: retención mayor que la cuota o `NONE`, archivelogs sin respaldar o aún requeridos por una standby, punto de restauración garantizado olvidado, archivos borrados desde el sistema operativo.

**Acción**, de menor a mayor riesgo:
1. Ampliar la cuota, si hay disco real:
```sql
ALTER SYSTEM SET db_recovery_file_dest_size=<nuevo_valor> SCOPE=BOTH SID='*';
```
2. Sacar contenido a otro medio (`BACKUP RECOVERY AREA` a cinta, o `BACKUP ARCHIVELOG ALL DELETE INPUT`). No incluye flashback logs. `DELETE INPUT` borra los originales ya respaldados.
3. Si se borraron archivos por fuera: `CROSSCHECK BACKUP;` y `DELETE EXPIRED BACKUP;`.
4. **Irreversible:** `DELETE OBSOLETE;` tras revisar `REPORT OBSOLETE`.
5. **Irreversible:** `DROP RESTORE POINT <nombre>;` se pierde la vuelta a ese punto.

No borres archivelogs que la standby o el respaldo aún necesitan; configura `CONFIGURE ARCHIVELOG DELETION POLICY` en vez de borrar a mano. Con `ORA-19816`, usa `CATALOG RECOVERY AREA`.

**Verificación:** `space_used` frente a `space_limit`, archivado funcionando (`ALTER SYSTEM ARCHIVE LOG CURRENT;`) y sin errores nuevos en `alert.log`. **Rollback:** devolver `db_recovery_file_dest_size` al valor anterior. Los borrados no tienen rollback.
## Validar datafiles y respaldos

**Diagnóstico** (no modifica datos; genera E/S)
```rman
VALIDATE DATABASE; BACKUP VALIDATE CHECK LOGICAL DATABASE ARCHIVELOG ALL;
RESTORE DATABASE VALIDATE; RESTORE ARCHIVELOG ALL VALIDATE; RESTORE DATABASE PREVIEW SUMMARY;
```

**Interpretación**
- `VALIDATE` y `BACKUP VALIDATE` revisan los archivos de la base; `RESTORE ... VALIDATE` lee los respaldos.
- `PREVIEW` solo consulta el repositorio, no lee las piezas. `RMAN-06026` indica que faltan respaldos.
- Los bloques dañados quedan en `v$database_block_corruption`.
- Para un archivo grande: `VALIDATE DATAFILE <n> SECTION SIZE <tamaño>;`. En CDB también existe `VALIDATE PLUGGABLE DATABASE`.

**Acción:** ante fallos, corrige el acceso a la pieza o genera un respaldo nuevo antes de necesitarlo.

**Verificación:** repetir sin pila de errores RMAN. **Rollback:** no aplica.
## Pérdida o daño de datafile

**Diagnóstico**
```sql
SELECT file#, status, error, recover, tablespace_name, name
FROM v$datafile_header
WHERE recover = 'YES' OR (recover IS NULL AND error IS NOT NULL);
SELECT file#, error, online_status, change#, time FROM v$recover_file;
```

**Interpretación**
- `error` no nulo: cabecera ilegible; descarta un fallo temporal de almacenamiento antes de restaurar.
- `error` nulo y `recover = 'YES'`: falta recuperación, quizá sin restauración.
- La cabecera sana no descarta corrupción interna. `v$recover_file` no es fiable con controlfile restaurado o recreado.

**Acción** (archivo no crítico, base abierta, `ARCHIVELOG`). Deja el archivo no disponible; confirma antes.
```sql
ALTER DATABASE DATAFILE <n> OFFLINE;
```
```rman
RESTORE DATAFILE <n>; RECOVER DATAFILE <n>;
```
```sql
ALTER DATABASE DATAFILE <n> ONLINE;
```
- Disco perdido: dentro de `RUN { }` usa `SET NEWNAME FOR DATAFILE <n> TO '<ruta>';`, `RESTORE`, `SWITCH DATAFILE ALL;`, `RECOVER`.
- Si hay copia imagen: `SWITCH DATAFILE <n> TO COPY;` y `RECOVER DATAFILE <n>;` evita restaurar.
- `SYSTEM` o undo: `STARTUP FORCE MOUNT;` (aborta la instancia: pide confirmación), `RESTORE DATAFILE <n>;`, `RECOVER DATAFILE <n>;`, `ALTER DATABASE OPEN;`. `RESTORE DATABASE;` y `RECOVER DATABASE;` solo si se perdió la mayoría.
- Datafile de PDB (no restaures toda la PDB por un datafile):
  - No `SYSTEM`: conectado a la PDB, `ALTER PLUGGABLE DATABASE DATAFILE <n> OFFLINE;`; en RMAN conectado a la PDB o a root, `RESTORE DATAFILE <n>;` y `RECOVER DATAFILE <n>;`; en la PDB, `ALTER PLUGGABLE DATABASE DATAFILE <n> ONLINE;`. La PDB no se puede cerrar con un datafile ausente.
  - `SYSTEM` de la PDB (**para todas las PDB**; confirma): desde root, `SHUTDOWN IMMEDIATE`, `STARTUP MOUNT`; en RMAN, `RESTORE DATAFILE <n>;` y `RECOVER DATAFILE <n>;`; en root, `ALTER DATABASE OPEN;` y `ALTER PLUGGABLE DATABASE ALL OPEN READ WRITE;`.
- En `NOARCHIVELOG` no hay recuperación completa: ver redo.

**Verificación:** las consultas de diagnóstico sin filas y el archivo `ONLINE`. **Rollback:** no hay reversión de una restauración sobre el mismo archivo. Con `SET NEWNAME` el original queda intacto. La recuperación completa no pierde transacciones confirmadas.
## Pérdida de controlfile

**Diagnóstico:** `ORA-00205` al montar; la ruta fallida aparece en `alert.log`. Revisa `CONTROL_FILES` y qué copias siguen sanas. Comprueba también redo y datafiles. **Interpretación**
- Queda al menos una copia actual: copiarla. No uses un respaldo y no hay `RESETLOGS`.
- Se perdieron todas: restaurar respaldo o recrear (`CREATE CONTROLFILE`, si los redo online están intactos).

**Acción** (requiere confirmación; `SHUTDOWN ABORT` corta las sesiones) Con copia sana: `SHUTDOWN ABORT`, corregir el medio, copiar el controlfile intacto sobre el dañado (o quitar la ruta de `CONTROL_FILES`) y `STARTUP`.

Sin copias, desde autobackup y sin catálogo:
```rman
STARTUP NOMOUNT; SET DBID <dbid>; RESTORE CONTROLFILE FROM AUTOBACKUP; ALTER DATABASE MOUNT;
RECOVER DATABASE; ALTER DATABASE OPEN RESETLOGS;
```
- Si el autobackup no aparece: `RESTORE CONTROLFILE FROM '<pieza>';`.
- Si también faltan datafiles: `RESTORE DATABASE;` antes de `RECOVER`.
- Si los redo online no sirven: recuperación incompleta con `UNTIL SCN|TIME|SEQUENCE`.
- Respaldos que el controlfile restaurado no conoce: `CATALOG START WITH '<ruta>';`.

**Verificación:** base abierta, todos los datafiles en línea, `LIST INCARNATION;` y respaldo completo nuevo. **Rollback:** antes de `OPEN RESETLOGS` se puede repetir la restauración con otra pieza. Después no hay vuelta simple. Activa `CONFIGURE CONTROLFILE AUTOBACKUP ON;` para el futuro.
## Pérdida de redo online

**Diagnóstico**
```sql
SELECT group#, status, member FROM v$logfile;
SELECT group#, thread#, sequence#, members, status, archived FROM v$log;
```

**Interpretación**

| Situación | Camino |
| --- | --- |
| Un miembro de grupo multiplexado (`INVALID`) | Sin pérdida; reemplazar miembro |
| Grupo completo `INACTIVE` | `CLEAR LOGFILE` |
| Grupo completo `ACTIVE` | Intentar `ALTER SYSTEM CHECKPOINT;`; si pasa a `INACTIVE`, lo anterior |
| Grupo `CURRENT`, o `ACTIVE` sin checkpoint posible | Recuperación incompleta y `RESETLOGS`: hay pérdida de datos |

Con varios grupos perdidos, manda el caso más grave.

**Acción** (confirma el grupo; errar aquí destruye redo) Miembro:
```sql
ALTER DATABASE DROP LOGFILE MEMBER '<ruta_dañada>';
ALTER DATABASE ADD LOGFILE MEMBER '<ruta_nueva>' TO GROUP <n>;
```
Grupo inactivo archivado:
```sql
ALTER DATABASE CLEAR LOGFILE GROUP <n>;
```
Inactivo sin archivar (**rompe la cadena de recuperación de los respaldos anteriores**):
```sql
ALTER DATABASE CLEAR UNARCHIVED LOGFILE GROUP <n>;
```
La cláusula `UNRECOVERABLE DATAFILE` implica eliminar después el datafile offline que dependía de ese log.

Actual o activo perdido: restaurar, recuperar hasta la secuencia anterior al log dañado (`SET UNTIL SEQUENCE <n>;` con `<n>` = secuencia perdida) y `ALTER DATABASE OPEN RESETLOGS;`. Si hay Data Guard, evalúa primero un failover; con flashback, `FLASHBACK DATABASE`. En `NOARCHIVELOG`: restaurar un respaldo consistente completo, `RECOVER DATABASE UNTIL CANCEL`, `CANCEL` y `OPEN RESETLOGS` (se pierde todo lo posterior al respaldo).

**Verificación:** `v$logfile` sin `INVALID`; el miembro nuevo protege al reutilizarse el grupo. Tras `CLEAR UNARCHIVED` o `RESETLOGS`, **respaldo completo inmediato**. **Rollback:** no existe para `CLEAR` ni para `RESETLOGS` en la práctica. Un miembro añadido se puede quitar con `DROP LOGFILE MEMBER`.
## Pérdida de spfile

**Diagnóstico:** error de arranque o de lectura en `alert.log`. La instancia en marcha puede seguir funcionando. Confirma con `LIST BACKUP OF SPFILE;`.

**Interpretación:** no se puede sobrescribir el spfile con el que arrancó la instancia; restaura a otra ruta. **Acción** (`STARTUP FORCE` aborta la instancia; confirma) Instancia arriba:
```rman
RESTORE SPFILE TO '<ruta_temporal>' FROM AUTOBACKUP;
```
Instancia caída:
```rman
SET DBID <dbid>; STARTUP FORCE NOMOUNT; RESTORE SPFILE FROM AUTOBACKUP;
```
Para generar un pfile: `RESTORE SPFILE TO PFILE '<ruta>' FROM AUTOBACKUP;`. Si queda en ruta no predeterminada, arranca con un pfile que contenga `SPFILE=<ruta>`. En RAC, respeta la ubicación compartida registrada del spfile.

**Verificación:** reiniciar en ventana y comparar parámetros (`v$parameter`); los cambios posteriores al autobackup se perdieron. **Rollback:** conserva el spfile o pfile previo y vuelve a arrancar con él.
## Corrupción de bloques (ORA-01578)

**Diagnóstico**
```sql
SELECT * FROM v$database_block_corruption;
```
```rman
VALIDATE DATAFILE <n> BLOCK <b>;
```
El error trae archivo y bloque (`ORA-01110` identifica el datafile).

**Interpretación**
- Física: checksum inválido, ceros o cabecera y cola que no coinciden. Lógica: contenido incoherente (`CHECK LOGICAL`).
- Varios bloques o repetición: sospecha almacenamiento o memoria.
- `RECOVER ... BLOCK` exige `ARCHIVELOG`, controlfile actual, respaldo full o level 0 y archivelogs sin huecos; no usa incrementales level 1. Puede tomar bloques de flashback logs o de una standby con consulta en tiempo real (Active Data Guard, con licencia).

**Acción** (modifica bloques; base montada o abierta)
```rman
RECOVER DATAFILE <n> BLOCK <b>;
# o bien, todo lo registrado:
RECOVER CORRUPTION LIST;
```
`RECOVER CORRUPTION LIST` repara solo la corrupción física registrada. Para corrupción lógica o sin respaldo utilizable, escala y evalúa recrear el objeto.

**Verificación:** repetir `VALIDATE`; la vista ya no lista los bloques. **Rollback:** no existe; la recuperación es completa y no descarta transacciones.
## Errores lógicos: flashback de tabla y DROP

**Diagnóstico**
```sql
SHOW RECYCLEBIN
SELECT object_name, original_name, type FROM dba_recyclebin;
SELECT name, value FROM v$parameter WHERE name = 'undo_retention';
SELECT current_scn FROM v$database;
```

**Interpretación:** tabla borrada sin `PURGE` puede volver desde la papelera (no en tablespaces de sistema). Cambios erróneos de datos: `FLASHBACK TABLE`, limitado por el undo disponible.

**Acción** (anota antes el SCN actual)
```sql
FLASHBACK TABLE <esquema.tabla> TO BEFORE DROP;
```

Si la tabla sigue existiendo y hay que volver sus datos a un SCN:

```sql
ALTER TABLE <esquema.tabla> ENABLE ROW MOVEMENT;
FLASHBACK TABLE <esquema.tabla> TO SCN <scn>;
```
Revisa dependencias entre tablas y restaura a mano los nombres de índices recuperados de la papelera. Los triggers se deshabilitan durante el flashback salvo que se pida lo contrario.

**Verificación:** consultar filas y estado de índices y restricciones. **Rollback:** para `FLASHBACK TABLE ... TO SCN`, repetirlo con el SCN anotado. Si `ROW MOVEMENT` no estaba activo antes, `ALTER TABLE <esquema.tabla> DISABLE ROW MOVEMENT;`. Restaurar desde la papelera solo se deshace volviendo a borrar.
## Flashback Database y puntos de restauración

**Diagnóstico**
```sql
SELECT flashback_on, current_scn FROM v$database;
SELECT oldest_flashback_scn, oldest_flashback_time FROM v$flashback_database_log;
SELECT name, scn, time, guarantee_flashback_database, storage_size FROM v$restore_point;
```

**Interpretación:** solo alcanza puntos dentro de la ventana o con punto garantizado; fuera de ella `ORA-38729` y la base no cambia. No sustituye un respaldo ante fallo de medios.

**Acción preventiva** (antes de un cambio; vigila la FRA)
```sql
CREATE RESTORE POINT <nombre> GUARANTEE FLASHBACK DATABASE;
```
Para quitarlo: `DROP RESTORE POINT <nombre>;`.

**Acción de retroceso** (indisponibilidad total y pérdida de lo posterior; confirma)
```sql
SHUTDOWN IMMEDIATE;
STARTUP MOUNT;
```
```rman
FLASHBACK DATABASE TO RESTORE POINT <nombre>;
```
```sql
ALTER DATABASE OPEN READ ONLY;
```
Si los datos son correctos: `SHUTDOWN IMMEDIATE`, `STARTUP MOUNT`, `ALTER DATABASE OPEN RESETLOGS;`. En CDB, para una sola PDB existe `FLASHBACK PLUGGABLE DATABASE <pdb> TO ...` con la PDB cerrada (con standby, ver la advertencia de PITR).

**Verificación:** validación funcional en solo lectura antes de `RESETLOGS`. **Rollback:** antes de `RESETLOGS`, `RECOVER DATABASE;` devuelve la base al presente. Alternativa sin perder datos nuevos: exportar con Data Pump los objetos en solo lectura, recuperar al presente e importar.
## Recuperación a un punto en el tiempo (PITR)

**Diagnóstico:** fija tiempo, SCN o secuencia del error (`alert.log`, `v$archived_log`, `v$database_incarnation`) y confirma respaldos anteriores a ese punto con `RESTORE DATABASE PREVIEW SUMMARY;`.

**Interpretación:** se pierde todo lo posterior en el alcance recuperado. Prefiere flashback o, para pocos objetos, una copia aparte. **Acción** (confirmación explícita; respalda antes el estado actual) Base completa, montada:
```rman
RUN {
  SET UNTIL SCN <scn>;
  RESTORE DATABASE;
  RECOVER DATABASE;
}
```
```sql
ALTER DATABASE OPEN RESETLOGS;
```
Una PDB (el resto sigue abierto), en la primaria, desde root. ⚠️ Con Data Guard, lee antes la nota que sigue al bloque:

```rman
ALTER PLUGGABLE DATABASE <pdb> CLOSE;
RUN {
  SET UNTIL SCN <scn>;
  RESTORE PLUGGABLE DATABASE <pdb>;
  RECOVER PLUGGABLE DATABASE <pdb>;
}
ALTER PLUGGABLE DATABASE <pdb> OPEN RESETLOGS;
```
Sin FRA, `RECOVER` de PDB puede exigir `AUXILIARY DESTINATION`. Alternativas a `SET UNTIL SCN`: `SET UNTIL TIME`, `SET UNTIL SEQUENCE`, `SET TO RESTORE POINT`.

⚠️ Con Data Guard, el PITR o flashback de una PDB puede detener el apply de **toda** la standby (`ORA-39874`/`ORA-39873`) si no hace flashback automático (*Data Guard Concepts*, 15.10). En la standby: cierra la base si está abierta (`ALTER DATABASE CLOSE;`); con flashback, `FLASHBACK PLUGGABLE DATABASE <pdb> TO SCN <scn_de_ORA-39873 menos 1>;`; sin él, en RMAN `RESTORE PLUGGABLE DATABASE <pdb> UNTIL SCN <scn_de_ORA-39873>;`. Después reinicia el apply.

**Verificación:** base abierta y datos validados con el negocio; `v$pdb_incarnation` para PDB; respaldo nuevo. **Rollback:** antes de `RESETLOGS`, `RECOVER DATABASE;` sin `UNTIL` avanza si existe todo el redo. Después, solo volviendo a la encarnación anterior con respaldos o flashback: trátalo como sin rollback.
## Clonar con DUPLICATE

**Diagnóstico:** confirma origen, destino (host, `DB_NAME`), rutas, espacio, conectividad Oracle Net, archivo de contraseñas y keystore. **Interpretación:** desde respaldo o `FROM ACTIVE DATABASE` (carga red e instancia de origen). La instancia auxiliar necesita al menos `DB_NAME`; en CDB además `ENABLE_PLUGGABLE_DATABASE=TRUE`. Desde origen RAC, `CLUSTER_DATABASE=FALSE` en la auxiliar.

**Acción**
```rman
DUPLICATE TARGET DATABASE TO <copia> FROM ACTIVE DATABASE;
```
- Se ejecuta conectado a origen (`TARGET`) y auxiliar, con la auxiliar en `NOMOUNT`.
- Rutas distintas: `DB_FILE_NAME_CONVERT`, `LOG_FILE_NAME_CONVERT`, `DB_CREATE_FILE_DEST` o `SET NEWNAME`.
- **Peligro:** `NOFILENAMECHECK` en el mismo host puede sobrescribir los archivos de origen. Úsalo solo en host remoto verificado.
- Verifica dos veces la conexión auxiliar antes de ejecutar. Para standby se usa `FOR STANDBY` (ver módulo de Data Guard).

**Verificación:** clon abierto, `name`, `dbid` y rutas propios; neutraliza jobs, database links y destinos que apunten a producción. **Rollback:** el origen no cambia; se descarta la copia (eliminación destructiva: confirma que actúas sobre el clon).
## Referencias
- *Oracle Database Backup and Recovery User's Guide*, 19c, E96241-21 (julio 2025): capítulos 7, 11, 12, 15–20, 25 y 36.
