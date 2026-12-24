# Oracle ASM 19c — operación y diagnóstico
## Alcance y cuándo cargar
Cargar ante problemas de la instancia ASM, disk groups sin espacio o sin montar, discos offline o con fallo, rebalanceo, alta, baja o reemplazo de discos, redundancia, `asmcmd`, SPFILE o password file en ASM y visibilidad de discos en Linux. No cubre ACFS/ADVM, Flex/Extended disk groups, file groups, Exadata ni la migración de bases a ASM.

## Antes de actuar
- Conectar a la instancia ASM del nodo (`ORACLE_SID=+ASM` o `+ASMn`, `ORACLE_HOME` de Grid Infrastructure) con `sqlplus / as sysasm`, o usar `asmcmd` como propietario de Grid.
- En RAC, revisar `GV$ASM_%` o `asmcmd lsdg -g`; un cambio de disk group afecta a todas las bases que lo usan.
- Registrar el estado inicial y guardar metadatos (no respalda datos):
```sql
SELECT instance_name, db_name, status FROM v$asm_client;
SELECT group_number, name, state, type, total_mb, free_mb,
       required_mirror_free_mb, usable_file_mb FROM v$asm_diskgroup_stat;
SELECT group_number, name, value FROM v$asm_attribute ORDER BY 1, 2;
SELECT * FROM v$asm_operation;
```
```text
ASMCMD> md_backup /ruta/asm_md.bkp -G data
ASMCMD> spget
ASMCMD> pwget --asm
ASMCMD> dsget
```
- Confirmar que existe un respaldo RMAN válido antes de tocar discos.
- Consultar `V$ASM_DISK` y `V$ASM_DISKGROUP` dispara descubrimiento de discos; para monitoreo frecuente usar `V$ASM_DISK_STAT` y `V$ASM_DISKGROUP_STAT`.

## Instancia ASM no arranca o hay que detenerla

**Diagnóstico**
```text
srvctl status asm -detail
srvctl config asm
ASMCMD> spget
```
Revisar el alert log de ASM.

**Interpretación**
- Al arrancar monta los disk groups de `ASM_DISKGROUPS`, los de voting files y OCR, y el que contiene su SPFILE.
- Una ruta de SPFILE errónea en el perfil GPnP impide el arranque normal.
- Los modos `NORMAL` e `IMMEDIATE` de `SHUTDOWN` devuelven error si hay bases conectadas (sin Flex ASM).

**Acción**
> Advertencia: detener ASM afecta a las bases que lo usan. `SHUTDOWN ABORT` y `STARTUP FORCE` (que hace abort) detienen las instancias de base conectadas; pedir confirmación explícita. Detener antes las bases y desmontar los file systems ACFS. Si el disk group contiene OCR o voting files, solo se desmonta deteniendo Clusterware (`crsctl stop crs`).

Arranque con SPFILE mal referenciado: crear un PFILE con una sola línea `SPFILE='+DATA/.../spfile'` y luego:
```sql
STARTUP PFILE=/ruta/init_asm.ora
```
```text
ASMCMD> spset +DATA/asm/asmparameterfile/asmspfile.ora
```
`STARTUP NOMOUNT` permite arrancar sin montar; `STARTUP RESTRICT` impide que las bases usen los disk groups.

- **Verificación**: `srvctl status asm`, `asmcmd lsdg` y `V$ASM_CLIENT`.
- **Rollback**: anotar el valor previo de `spget` y restaurarlo con `spset`. Un `SHUTDOWN ABORT` no se deshace: implica recuperación en el siguiente arranque.

## Disk group sin espacio

**Diagnóstico**
```text
ASMCMD> lsdg
ASMCMD> du +DATA
ASMCMD> lsof -G data
```
```sql
SELECT name, failgroup, total_mb, free_mb, os_mb, state
FROM v$asm_disk WHERE group_number = <n> ORDER BY failgroup, name;
```

**Interpretación**
- `FREE_MB` y `TOTAL_MB` son brutos; en mirroring usar `USABLE_FILE_MB`.
- `REQUIRED_MIRROR_FREE_MB` es la reserva para recuperar redundancia tras la peor falla tolerada. En `NORMAL`, `USABLE_FILE_MB = (FREE_MB - REQUIRED_MIRROR_FREE_MB) / 2`.
- `USABLE_FILE_MB` negativo: quizá no se puedan crear archivos y la próxima falla puede dejar archivos con redundancia reducida. Agregar espacio pronto.
- En `FLEX` y `EXTENDED` esas dos columnas muestran 0 (sin valor, no "sin espacio").
- Puede haber `FREE_MB` disponible y fallar escrituras porque un disco está lleno (desbalance).

**Acción**: en este orden: (1) liberar archivos desde la base o RMAN, no desde ASM; (2) si hay desbalance, rebalancear; (3) agregar discos o redimensionar tras ampliar las LUN.
> Advertencia: `RESIZE` cambia el tamaño de todos los discos; el nuevo tamaño no puede superar la capacidad de cada LUN.
```sql
-- sin SIZE usa el tamaño que informa el SO
ALTER DISKGROUP data RESIZE ALL SIZE 100G;
```

- **Verificación**: repetir la consulta de capacidad y `V$ASM_OPERATION`.
- **Rollback**: `RESIZE ALL SIZE <tamaño_anterior>`; reducir falla si los extents no caben bajo el nuevo límite. No achicar la LUN antes de que ASM confirme.

## Disk group no monta

**Diagnóstico**
```sql
SELECT group_number, name, state FROM v$asm_diskgroup;
SELECT group_number, name, path, header_status, mount_status, mode_status, failgroup
FROM v$asm_disk;
SHOW PARAMETER asm_disk
```
Revisar el alert log de ASM y la visibilidad en Linux (última sección).

**Interpretación**
- Sin `FORCE`, el montaje falla si hay discos dañados o ausentes. En `EXTERNAL` deben estar todos.
- Disco ausente: permisos, multipath o `ASM_DISKSTRING` antes que pérdida real.

**Acción**: primero recuperar el acceso al disco y montar normalmente. Los montajes en el arranque dependen de `ASM_DISKGROUPS`.
```sql
ALTER DISKGROUP data MOUNT;
```
> Advertencia (`MOUNT FORCE`): solo `NORMAL`/`HIGH`; deja offline los discos inaccesibles, reduce redundancia e inicia el reloj de `DISK_REPAIR_TIME`, tras el cual se descartan definitivamente. Falla si todos los discos están disponibles o si otra instancia del cluster ya montó el grupo. Requiere confirmación.
```sql
ALTER DISKGROUP data MOUNT FORCE;
```
Mantenimiento en una sola instancia, sin clientes: `ASMCMD> mount --restrict data`.

- **Verificación**: `asmcmd lsdg` y, en cluster, `lsdg -g`.
- **Rollback**: `ALTER DISKGROUP data DISMOUNT;` (falla con archivos abiertos). Tras `MOUNT FORCE`, desmontar no recupera discos ya descartados. `DISMOUNT FORCE` o `umount -f` cortan el acceso con archivos abiertos: evitar.

## Disco offline o con fallo

**Diagnóstico**
```sql
SELECT group_number, name, failgroup, path, mode_status, mount_status,
       state, repair_timer, read_errs, write_errs
FROM v$asm_disk ORDER BY group_number, failgroup, name;
```
`asmcmd lsdg` muestra `Offline_disks`.

**Interpretación**
- `REPAIR_TIMER` indica los segundos que quedan antes del drop automático; solo avanza con el disk group montado.
- `DISK_REPAIR_TIME` (12h por defecto) aplica a `NORMAL` y `HIGH`; cambiarlo no afecta a discos ya offline.
- Un error de escritura deja el disco offline; si hay demasiados partners offline, ASM desmonta el disk group. En `EXTERNAL` un error de escritura desmonta el grupo.
- Falla transitoria (cable, HBA, controladora): reparar y poner online; fast mirror resync (compatibilidad 11.1+) copia solo lo pendiente.

**Acción**
```sql
ALTER DISKGROUP data ONLINE DISK data_0001;
```
Si cayó un failgroup entero:
```sql
ALTER DISKGROUP data ONLINE DISKS IN FAILGROUP fg2;
```
Para todos los discos offline:
```sql
ALTER DISKGROUP data ONLINE ALL;
```
```text
ASMCMD> online -G data -D data_0001 --power 4
```
Para ganar tiempo antes del próximo offline (no sirve para discos ya offline; repetir `OFFLINE ... DROP AFTER` sí reinicia su plazo):
```sql
ALTER DISKGROUP data SET ATTRIBUTE 'disk_repair_time' = '24h';
```
> Advertencia: `OFFLINE` reduce redundancia; `DROP AFTER 0m` descarta el disco de inmediato y no admite `UNDROP` una vez completado.
```sql
ALTER DISKGROUP data OFFLINE DISK data_0001 DROP AFTER 3h;
```
Un disco offline no admite `DROP DISK`; para descartarlo antes, usar `OFFLINE ... DROP AFTER 0m` o reemplazarlo (abajo).

- **Verificación**: `V$ASM_OPERATION` muestra `RESYNC`, `REBALANCE` y `COMPACT` en `PASS`; `asmcmd lsop` estima el resync.
- **Rollback**: de `OFFLINE`, `ONLINE DISK` antes de que venza el plazo. De `SET ATTRIBUTE`, restaurar el valor anotado.

## Rebalanceo lento, detenido o con impacto en la carga

**Diagnóstico**
```sql
SELECT * FROM v$asm_operation;
SHOW PARAMETER asm_power_limit
```
```text
ASMCMD> lsop
```

**Interpretación**
- Potencia 0 a 1024 (0 a 11 si `COMPATIBLE.ASM` < 11.2.0.2); por defecto 1; 0 detiene el rebalanceo.
- Más potencia acelera y consume más I/O, CPU y PGA.
- Cada instancia procesa un rebalanceo a la vez; en RAC otros pueden correr en otros nodos.
- Si un disco fue descartado, subir la potencia acorta el periodo con redundancia reducida.

**Acción**
> Advertencia: afecta el I/O de producción. `POWER 0` deja el grupo sin terminar de redistribuir.
```sql
ALTER DISKGROUP data REBALANCE MODIFY POWER 8;
```
Sin operación en curso, para lanzarlo manualmente:
```sql
ALTER DISKGROUP data REBALANCE POWER 4;
```
`WAIT` espera el fin; interrumpirlo con Ctrl+C no cancela el rebalanceo. Si se omiten fases con `WITH`/`WITHOUT`, `V$ASM_OPERATION` muestra `ORA-59000` al final.

Para estimar antes de un cambio:
```sql
EXPLAIN WORK FOR ALTER DISKGROUP data DROP DISK data_0000;
-- unidades de asignación a mover
SELECT est_work FROM v$asm_estimate;
```

- **Verificación**: `V$ASM_OPERATION` sin filas para el grupo; revisar alert log si se relanza o falla.
- **Rollback**: volver a la potencia anterior (`MODIFY POWER n`, o `MODIFY POWER` sin valor para el predeterminado). El movimiento ya hecho no se revierte.

## Agregar, quitar o reemplazar discos

**Diagnóstico**
```sql
SELECT name, path, header_status, os_mb, group_number FROM v$asm_disk;
```

**Interpretación**
- `CANDIDATE`, `PROVISIONED` (preparado con ASMFD/ASMLIB) y `FORMER` se agregan sin `FORCE`. `MEMBER` o `FOREIGN` exigen `FORCE`: verificar primero de quién es.
- Los discos nuevos deben tener el mismo tamaño que los del grupo; mantener failure groups parejos.
- Sin `FAILGROUP`, cada disco queda en su propio failure group.

**Acción**
> Advertencia: todas lanzan rebalanceo. Revisar cada ruta; un comodín amplio puede tomar discos no previstos. `ADD ... FORCE` sobrescribe un disco que puede pertenecer a otro grupo o cluster: datos perdidos sin rollback.
Alta:

```sql
ALTER DISKGROUP data ADD DISK '/dev/ruta1' NAME data_new1 REBALANCE POWER 4;
```

Migración: alta y baja en una sentencia (un solo rebalanceo y espacio garantizado):

```sql
ALTER DISKGROUP data ADD DISK '/dev/ruta_nueva' DROP DISK data_0003 REBALANCE POWER 4;
```

Reemplazo de disco dañado o ausente:

```sql
ALTER DISKGROUP data REPLACE DISK data_0003 WITH '/dev/ruta_nueva' POWER 4;
```

Baja simple (puede fallar sin espacio suficiente en el resto):

```sql
ALTER DISKGROUP data DROP DISK data_0003;
```

> `DROP DISK` retorna antes de terminar. No retirar ni reutilizar la LUN hasta que `HEADER_STATUS` sea `FORMER`. Advertencia (`DROP DISK ... FORCE`): descarta sin leer el disco, deja redundancia reducida hasta completar el rebalanceo y una segunda falla puede perder datos. No disponible en `EXTERNAL`. Sin `UNDROP`. Requiere confirmación.

- **Verificación**: `V$ASM_OPERATION`, `HEADER_STATUS`, `lsdg`.

- **Rollback**: alta → `DROP DISK` del disco agregado (otro rebalanceo); baja pendiente sin `FORCE` → `ALTER DISKGROUP data UNDROP DISKS;`; baja completada → `ADD DISK` de nuevo; `REPLACE` y las variantes `FORCE` → sin deshacer.

## Redundancia, failure groups y compatibilidad

**Diagnóstico**: `type` en `V$ASM_DISKGROUP`, `failgroup` en `V$ASM_DISK`, atributos `compatible.%` en `V$ASM_ATTRIBUTE`.

**Interpretación**

| Tipo | Mirroring por defecto | Mínimo de failure groups |
| --- | --- | --- |
| `EXTERNAL` | Ninguno (protege el almacenamiento) | — |
| `NORMAL` | Doble | 2 (recomendado 3) |
| `HIGH` | Triple | 3 (recomendado 5) |
| `FLEX` | Doble en grupos nuevos, por file group | ver libro |

- Un failure group agrupa discos que pueden fallar juntos (misma controladora, bandeja o cabina).
- Un quorum failure group aporta copia de PST sin la capacidad de uno regular.

**Acción**
> Advertencia: subir `compatible.asm`, `compatible.rdbms` o `compatible.advm` es irreversible y puede excluir clientes de versiones anteriores. Requiere confirmación.
```sql
ALTER DISKGROUP data SET ATTRIBUTE 'compatible.asm' = '19.0';
```

- **Verificación**: `V$ASM_ATTRIBUTE` y `SOFTWARE_VERSION`/`COMPATIBLE_VERSION` de `V$ASM_CLIENT`.
- **Rollback**: no hay. Volver atrás exige crear otro disk group y restaurar en él los archivos.

## Metadatos inconsistentes y eliminación de disk groups

**Diagnóstico**: con el grupo montado; `NOREPAIR` solo informa en el alert log.
```sql
ALTER DISKGROUP data CHECK ALL NOREPAIR;
```

**Interpretación**: errores de metadatos o corrupción repetida requieren análisis con Oracle Support.

**Acción**
> Advertencia: `CHECK ... REPAIR` (o `asmcmd chkdg --repair data`) modifica metadatos y no tiene rollback. Advertencia: `DROP DISKGROUP ... INCLUDING CONTENTS` destruye todos los archivos; `DROP DISKGROUP ... FORCE` borra cabeceras de un grupo que no monta sin verificar si otra instancia del almacenamiento compartido lo usa. Ambos irreversibles: verificar respaldo, discos y clusters, y pedir confirmación.

- **Verificación**: repetir `CHECK ... NOREPAIR`; tras un drop, discos en `FORMER`.
- **Rollback**: no hay. Recrear el grupo, `md_restore` (solo metadatos) y restaurar datos con RMAN.
```text
ASMCMD> md_restore /ruta/asm_md.bkp --full -G data
```

## SPFILE y password file de ASM

**Diagnóstico**: `spget`, `pwget --asm`, `srvctl config asm`; en la base, `SELECT file_name FROM v$passwordfile_info;`.

**Interpretación**
- El password file en ASM solo sirve con ASM arriba y el disk group montado; el arranque usa autenticación del SO.
- En cluster, no crear con `orapwd` un password file ASM nuevo si se perdió: restaurar el respaldo (ver My Oracle Support).

**Acción**: respaldar en otro disk group (no cambia la ubicación activa):
```text
ASMCMD> spcopy +DATA/ASM/ASMPARAMETERFILE/<archivo> +FRA/spfileasm.bkp
ASMCMD> pwcopy +DATA/orapwasm +FRA/orapwasm.bkp
```
> Advertencia: `spcopy -u`, `spset`, `spmove`, `pwcopy --asm`, `pwset` y `pwmove` cambian la ubicación activa. Un SPFILE nuevo rige tras reiniciar ASM.
```text
ASMCMD> spcopy -u +FRA/spfileasm.bkp +DATA/ASM/spfileasm.ora
ASMCMD> pwset --asm +FRA/orapwasm.bkp
```
```sql
ALTER SYSTEM FLUSH PASSWORDFILE_METADATA_CACHE;
```

- **Verificación**: `spget`, `pwget --asm`, `V$PASSWORDFILE_INFO`.
- **Rollback**: `spset` o `pwset --asm` con las rutas anotadas antes del cambio.

## Discos no visibles en Linux

**Diagnóstico**
```text
ASMCMD> dsget
ASMCMD> lsdsk --discovery --candidate
ASMCMD> afd_state
ASMCMD> afd_lsdsk
```
Comprobar en el SO, en **todos** los nodos, propietario, grupo, permisos de lectura y escritura y persistencia (udev), y el pseudo-dispositivo multipath.

**Interpretación**
- Propietario y grupo según la instalación (por ejemplo `grid:asmadmin`).
- `ASM_DISKSTRING` vacío usa la ruta por defecto de la plataforma; cada nodo debe descubrir todos los discos.
- Con multipath, apuntar solo al pseudo-dispositivo; varias rutas al mismo disco producen error.
- ASM descubre particiones, pero no las que incluyen la tabla de particiones.

**Acción**
> Advertencia: un `diskstring` que excluya discos en uso o voting files puede impedir el montaje; `dsset` los valida contra los grupos montados. Etiquetar con `afd_label` un disco equivocado puede destruir su uso; no usar `--force` sin verificar.
```text
ASMCMD> dsset '/dev/rdsk/mydisks/*'
ASMCMD> afd_label DATA05 /dev/ruta
ASMCMD> afd_scan
```
Las rutas son ejemplos; conservar en la cadena las que ya están en uso.

- **Verificación**: `lsdsk --candidate` en cada nodo.
- **Rollback**: `dsset` con la cadena anotada; `afd_unlabel` solo para la etiqueta recién creada y sin usar.

## Referencias
*Oracle Automatic Storage Management Administrator's Guide*, 19c, F34287-06 (julio 2022):
- Capítulo 2: preparación de almacenamiento y multipath.
- Capítulo 3: instancia ASM, parámetros, SPFILE y password file.
- Capítulo 4: disk groups, discos, rebalanceo, redundancia y compatibilidad.
- Capítulo 6: vistas `V$ASM_%`.
- Capítulo 10: `asmcmd`.
- Capítulo 21: Oracle ASM Filter Driver.

Licencias: el uso de varias instancias sobre una base requiere RAC (ver instrucciones base).
