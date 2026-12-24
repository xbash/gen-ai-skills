# Instalación, parcheo y actualización a Oracle 19c en Linux

## Alcance y cuándo cargar
Instalación de software 19c y Grid Infrastructure (GI), parcheo básico (RU con OPatch, `opatchauto`, `datapatch`), actualización con AutoUpgrade, sus fallos y la vuelta atrás.

No cubre creación ni administración de bases, standby de Data Guard en detalle, ni el README de un parche concreto (My Oracle Support, MOS).

## Antes de actuar
- Confirma origen (versión y RU), destino, edición (EE o SE2), CDB o non-CDB, RAC, Restart o instancia única, y si hay standby.
- Lee `compatible`: decide si el downgrade sigue siendo posible.
- Ten un respaldo RMAN restaurable y probado. Un punto de restauración garantizado (GRP) no lo sustituye.
- Instala en un Oracle home nuevo (out-of-place): conserva el home anterior para volver.
- Descarga el `autoupgrade.jar` más reciente desde MOS (2485457.1).
```sql
SELECT name, value FROM v$parameter WHERE name = 'compatible';
SELECT comp_id, comp_name, version, status FROM dba_registry ORDER BY comp_id;
SELECT owner, object_name, object_type FROM dba_invalid_objects;
```
```bash
$ORACLE_HOME/OPatch/opatch lsinventory
```
Guarda la salida de estas consultas: es la línea base para comparar después.

## Preparar el servidor (prechecks de instalación)

**Diagnóstico**
```bash
df -h /tmp
cat /etc/oraInst.loc
# Desde el GI home nuevo ya descomprimido
./runcluvfy.sh stage -pre crsinst -n node1,node2    # clúster
./runcluvfy.sh stage -pre hacfg                     # Oracle Restart
```

**Interpretación**
- `/tmp` requiere al menos 1 GB libre.
- Swap (base de datos): 1,5 × RAM con 1–2 GB; igual a la RAM entre 2 y 16 GB; 16 GB por encima. Con HugePages, descuenta esa memoria antes de calcular.
- Ni el Oracle home ni el Oracle base pueden ser enlaces simbólicos, tampoco sus directorios padre.

**Acción** (advertencia: modifica el sistema operativo; hazlo como `root` en ventana)
```bash
dnf install oracle-database-preinstall-19c    # Oracle Linux; en OL7, yum
```
Si el instalador genera `runfixup.sh`, léelo antes de ejecutarlo.

**Verificación:** repite `runcluvfy.sh`. Que los scripts de corrección terminen no garantiza que todos los requisitos se cumplan.

**Rollback:** no hay reversión automática. Anota los valores de kernel, límites y paquetes antes del cambio para restaurarlos a mano.

## Instalar el software de base de datos 19c

**Diagnóstico:** inventario existente en `/etc/oraInst.loc`, espacio en el destino y RU a aplicar.

**Acción** (advertencia: crea un home y lo registra en el inventario; no toca bases existentes)
```bash
# como oracle, en un directorio nuevo
mkdir -p /u01/app/oracle/product/19.0.0/dbhome_1
cd /u01/app/oracle/product/19.0.0/dbhome_1
unzip -q /tmp/db_home.zip
./runInstaller -applyRU <directorio_del_parche>
```
- Ejecuta solo el `runInstaller` de la raíz del home, no el de `oui/bin`.
- Ejecuta `root.sh` (y `orainstRoot.sh` si lo pide) como `root` cuando el asistente lo indique.
- Actualiza OPatch según exija el README del RU.

**Verificación:** `opatch lsinventory` muestra el RU. Ante fallo, revisa `installActions<fecha>.log` en `oraInventory/logs`.

**Rollback:** desinstala el home nuevo con su propio `deinstall`. Advertencia: borra software y configuración; revisa primero con `-checkonly` y nunca uses el `deinstall` de otra versión.
```bash
$ORACLE_HOME/deinstall/deinstall -checkonly
```

## Falla `root.sh` o `rootupgrade.sh` al instalar GI

**Diagnóstico**
```bash
crsctl check cluster -all
crsctl query crs activeversion -f
olsnodes -t -n
```

**Interpretación:** identifica en qué nodo y paso falló (paquete faltante, red, almacenamiento) antes de reintentar.

**Acción** (advertencia: desconfigura Clusterware en ese nodo; detén antes bases, servicios, listeners y ACFS/ADVM. Solo para una instalación fallida, nunca sobre un clúster productivo sano)
```bash
# como root, en el nodo fallido
<GI_home>/crs/install/rootcrs.sh -deconfig -force
# Oracle Restart:
<GI_home>/crs/install/roothas.sh -deconfig -force
```
Corrige la causa y vuelve a ejecutar `root.sh`. La opción `-lastnode` elimina la configuración de todo el clúster, incluidos OCR y voting files: úsala solo si vas a rehacerlo entero.

Si `root.sh` no puede completarse en el primer nodo, desde otro: `root.sh -force -first` (actualización: `rootupgrade.sh -force -first`).

**Verificación:** `crsctl check cluster -all` con todos los servicios en línea.

**Rollback:** la desconfiguración no se deshace; se reconfigura ejecutando `root.sh`.

## Parchear GI y base con un RU

**Diagnóstico**
```bash
crsctl query crs activeversion -f       # nivel de parche y estado del clúster
$ORACLE_HOME/OPatch/opatch lsinventory
```

**Interpretación:** el estado debe ser `NORMAL` antes de empezar. Detén los trabajos de Data Pump y no lances nuevos durante el mantenimiento.

**Acción** (advertencia: reinicia servicios del nodo; respalda home e inventario, y sigue el README del parche)
```bash
# como root, un nodo a la vez (rolling)
<GI_home>/OPatch/opatchauto apply <directorio_parche>/<patch_ID>
```
Alternativa out-of-place zero-downtime (RAC, GI RU 19.16 o posterior; en el asistente no marques la ejecución automática de scripts): descomprime en un GI home nuevo, ejecuta `gridSetup.sh -switchGridHome -applyRU <directorio>` y, por nodo, `root.sh -transparent -nodriverupdate`. Bases anteriores a 19c sí paran sus instancias.

Si solo parchaste binarios de base de datos, aplica los cambios SQL con la base abierta:
```bash
cd $ORACLE_HOME/OPatch
./datapatch -verbose
```

**Verificación:** `crsctl query crs activeversion -f` en `NORMAL` con el nivel esperado; `opatch lsinventory`; revisa el log de `datapatch` y los objetos inválidos.

**Rollback**
- In-place: el comando de reversión está en el README del parche; confírmalo antes de aplicar.
- Out-of-place, fallo a mitad: como `root`, `<GI_nuevo>/crs/install/rootcrs.sh -prepatch -dstcrshome <GI_anterior> -rollback` y luego el mismo comando con `-postpatch`. En zero-downtime, añade `-nodriverupdate -transparent` a ambos.
- Out-of-place, todos los nodos ya en el home nuevo: desbloquea el anterior (`rootcrs.sh -unlock -crshome <GI_anterior>`, como `root`) y ejecuta desde él `gridSetup.sh -silent -switchGridHome` como `grid`.

## Clusterware no arranca y hay que parchear

**Acción** (advertencia: deja el nodo fuera de servicio; un nodo a la vez). Repite en cada nodo desde `stop crs` hasta `clscfg -patch` (tras el primero, los demás admiten paralelo):
```bash
crsctl stop crs                                    # root
<GI_home>/crs/install/rootcrs.sh -unlock           # root
<GI_home>/OPatch/opatch apply <dir>/<patch_ID>     # grid
<GI_home>/rdbms/install/rootadd_rdbms.sh           # root
<GI_home>/crs/install/rootcrs.sh -lock             # root
<GI_home>/bin/clscfg -localpatch                   # root
crsctl query crs activeversion -f
crsctl start rollingpatch      # solo si no está en ROLLING PATCH, desde un nodo en línea
crsctl start crs                                   # root
<GI_home>/bin/clscfg -patch                        # root
```
Solo cuando **todos** los nodos terminaron:
```bash
crsctl stop rollingpatch
```
`start/stop rollingpatch` a mano vale únicamente en este procedimiento.

**Verificación:** `crsctl query crs activeversion -f` en `NORMAL` con el mismo nivel de parche. **Rollback:** como en la sección anterior. Nunca dejes el home desbloqueado.

## Evaluar la base antes de actualizar

**Diagnóstico** (`analyze` solo consulta; puede correr en horario laboral y antes de instalar el home destino)
```text
global.autoupg_log_dir=/u01/app/oracle/autoupgrade
upg1.sid=ORCL
upg1.source_home=/u01/app/oracle/product/12.2.0/dbhome_1
upg1.target_home=/u01/app/oracle/product/19.0.0/dbhome_1
```
```bash
java -jar autoupgrade.jar -config config.cfg -mode analyze
java -jar autoupgrade.jar -listchecks
```

**Interpretación:** revisa `status.html` y `status.json` bajo `cfgtoollogs/upgrade/auto/status/` del directorio de log. Resuelve todo lo que no tenga corrección automática. Cada instancia simultánea de AutoUpgrade necesita su propio `autoupg_log_dir`.

**Acción:** `-mode fixups` corrige el origen. Advertencia: modifica la base y **no** crea GRP; respalda antes.

**Verificación:** repite `analyze` hasta que no queden errores.

**Rollback:** sin reversión automática de los fixups; solo restauración desde respaldo.

## Actualizar la base con AutoUpgrade (`deploy`)

**Diagnóstico**
```sql
SELECT log_mode, flashback_on FROM v$database;
SHOW PARAMETER db_recovery_file_dest
```

**Interpretación**
- `deploy` crea el GRP y necesita `ARCHIVELOG` y FRA dimensionada. Vigila su espacio: con GRP activo los flashback logs no se purgan.
- SE2 o `NOARCHIVELOG`: no hay Flashback Database; pon `restoration=no` y respalda y restaura por tu cuenta.
- TDE: el keystore necesita auto-login para que AutoUpgrade lo copie; desactívalo después.
- Standby: valora `defer_standby_log_shipping=yes` (difiere todos los `log_archive_dest_n`; hay que rehabilitarlos) y planifica la standby con la guía de Data Guard.

**Acción** (advertencia: apaga y actualiza la base; ventana, respaldo verificado y confirmación explícita. Habilitar `ARCHIVELOG`, si falta, exige otro reinicio)
```bash
java -jar autoupgrade.jar -config config.cfg -mode deploy
```
Mantén `drop_grp_after_upgrade=no` (valor por defecto) hasta que la aplicación valide, y no actives `raise_compatible` en la misma ventana. Seguimiento en la consola `upg>`: `lsj`, `status -job <n>`, `logs`.

**Verificación**
- `dba_registry` con componentes `VALID` (u `OPTION OFF`) e inválidos comparados con la línea base.
- Resumen `upg_summary.rpt`; `utlusts.sql` solo después de `utlrp.sql`.

**Rollback** (advertencia: vuelve la base al GRP y **se pierde todo lo escrito desde entonces**)
```bash
java -jar autoupgrade.jar -config config.cfg -restore -jobs <n>
```
Requiere el GRP creado por AutoUpgrade. Al darlo por bueno, elimina el GRP (`DROP RESTORE POINT <nombre>`); desde entonces este camino ya no existe.

## El job de AutoUpgrade falla

**Diagnóstico**
```text
upg> lsj
upg> status -job <n>
upg> logs
```
```bash
java -jar autoupgrade.jar -error_code UPG-1400
```

**Interpretación**

| Error | Causa probable |
| --- | --- |
| `ORA-01650` a `ORA-01655` | Sin espacio en `SYSTEM`, `SYSAUX`, undo o temp |
| `ORA-04031` | Shared pool insuficiente |
| `ORA-19815` | FRA llena |
| `ORA-00020` al correr `utlrp.sql` | `processes` insuficiente |
| `ORA-28365` | Wallet TDE cerrado |
| `ORA-27248` | Job `DRA_REEVALUATE_OPEN_FAILURES` en ejecución |

**Acción** (advertencia: ampliar recursos modifica la base; anota los valores anteriores)
```text
upg> resume -job <n>
```
- AutoUpgrade reanuda desde el punto de fallo. `-restore_on_fail` en `deploy` restaura solo los jobs fallidos.
- Si solo falló `datapatch`, no repitas la actualización: ejecuta `./datapatch -verbose` desde `$ORACLE_HOME/OPatch`.
- No uses `ignore_errors` sin entender el error o sin indicación de Oracle Support.
- `-clear_recovery_data` borra la información de reanudación del job: no lo uses para "destrabar" uno recuperable.

**Verificación:** job completado sin errores y comprobaciones de la sección anterior.

**Rollback:** `-restore` como arriba; los cambios de recursos se revierten a los valores anotados.

## Tareas posteriores y COMPATIBLE

**Diagnóstico:** objetos inválidos y estado de componentes.

**Acción** (AutoUpgrade recompila solo esquemas mantenidos por Oracle; recompilar consume CPU)
```bash
# CDB, como oracle, desde $ORACLE_HOME/rdbms/admin
$ORACLE_HOME/perl/bin/perl catcon.pl -n 1 -e -b utlrp -d '''.''' utlrp.sql
```
```sql
EXEC DBMS_STATS.GATHER_DICTIONARY_STATS;
-- con carga representativa
EXEC DBMS_STATS.GATHER_FIXED_OBJECTS_STATS;
```
Actualiza la zona horaria (`timezone_upg`) si no lo hizo AutoUpgrade.

**COMPATIBLE** (advertencia: **irreversible**, elimina el downgrade; súbelo solo tras validar, nunca por aplicar un RU, y sin GRP pendiente). Con Data Guard, súbelo primero en **todas** las standby y después en la primaria.
```sql
ALTER SYSTEM SET COMPATIBLE = '19.0.0' SCOPE=SPFILE;
```

**Verificación:** reinicia en la ventana y consulta `v$parameter`.

**Rollback:** no existe una vez reiniciada la base. Lo mismo aplica a `compatible.asm` de los diskgroups: después de subirlo, el ASM anterior no los monta.

## Downgrade de la base

**Diagnóstico:** `compatible` sin subir, versión de origen y componentes. Con standby, sigue el procedimiento de Data Guard.

**Interpretación**

- Si `compatible` se elevó, no hay downgrade: solo restaurar respaldo o exportar e importar.
- Destinos: non-CDB hasta 11.2.0.4; CDB o PDB hasta 12.1.0.2. No se puede bajar a una versión o RU anterior al de origen.
- Con GRP vigente y sin datos nuevos que conservar, `-restore` es más simple; el downgrade sí conserva las transacciones.

**Acción** (advertencia: parada total; respaldo completo previo y confirmación explícita)
```sql
-- home 19c; en RAC, CLUSTER_DATABASE=FALSE antes
STARTUP DOWNGRADE
-- solo CDB
ALTER PLUGGABLE DATABASE ALL OPEN DOWNGRADE;
```
```bash
cd $ORACLE_HOME/bin && ./dbdowngrade            # o ./dbdowngrade -c 'PDB1' para esa PDB
```
Al terminar, `SHUTDOWN IMMEDIATE` todavía en el home 19c. Luego, con el home anterior en `ORACLE_HOME`, `PATH` y `oratab`: `STARTUP UPGRADE` (y abrir las PDB en upgrade), ejecutar `catrelod.sql` (CDB: con `catcon.pl`), reiniciar, ejecutar `utlrp.sql` y restaurar `CLUSTER_DATABASE`.

**Verificación:** `dba_registry` en la versión anterior y sin componentes `INVALID`.

**Rollback:** volver a actualizar, o restaurar el respaldo tomado antes del downgrade.

**Fallos:** `ORA-39709` indica un componente sin degradar; corrige lo que diga el log y repite `catdwgrd.sql`. `ORA-20001` puede deberse a registros en `UNIFIED_AUDIT_TRAIL`: consérvalos antes de purgarlos.

## Actualizar Grid Infrastructure a 19c

**Diagnóstico**
```bash
crsctl query crs activeversion
./runcluvfy.sh stage -pre crsinst -upgrade -rolling -src_crshome <GI_origen> -dest_crshome <GI_19c> -dest_version 19.0.0.0.0 -fixup -verbose
./gridSetup.sh -dryRunForUpgrade
```

**Interpretación:** errores del ensayo en `gridSetupActions<timestamp>.log`. El dry-run no aplica a Oracle Restart. Advertencia: no es de solo lectura; ejecuta `rootupgrade.sh` en el nodo local y registra el home nuevo.

**Acción** (advertencia: rolling; respalda OCR y ten ventana. GI debe ser igual o posterior a las bases)

Como `grid`, ejecuta `./gridSetup.sh` (con `-applyRU` si corresponde) y elige la actualización. `rootupgrade.sh`: primero el nodo local, después los demás en paralelo salvo uno, y ese al final.

**Verificación:** `crsctl query crs activeversion -f` muestra 19c y `NORMAL`. Revisa ubicación de respaldos de OCR, password file de ASM y scripts que apuntaban al home antiguo.

**Nodo inalcanzable:** la versión activa sigue siendo la anterior. `rootupgrade.sh -force` completa la actualización (advertencia: confirma que los demás nodos activos ya se actualizaron); el nodo ausente se une después con `rootupgrade.sh -join -existingnode <nodo>`.

**Rollback** (advertencia: parada del clúster; solo a la versión de origen, y las bases 19c registradas no arrancarán tras volver)

- Fallo antes de completar, o vuelta posterior: `rootcrs.sh -downgrade` como `root` en cada nodo, el último al final, y reactivación del home anterior en el inventario. Los pasos varían según versión de origen y tipo de clúster (incluye borrar la base de gestión MGMTDB): sigue el capítulo 11 para tu caso.
- Oracle Restart: hay que desconfigurar, reinstalar el anterior y volver a registrar bases y servicios.

## Referencias
- *Database Installation Guide, 19c for Linux*, E96432-45: cap. 1 (checklist), 4 (configuración del SO), 10 (GI standalone), 11 (instalación) y 13 (desinstalación).
- *Grid Infrastructure Installation and Upgrade Guide, 19c for Linux*, E96272-45: cap. 9 (instalación), 11 (actualización, parches y downgrade) y 12 (desconfiguración).
- *Database Upgrade Guide, 19c*, E96252-85: cap. 1 (`compatible`), 3 (AutoUpgrade), 5 (fallos), 6 (posactualización) y 8 (downgrade).
