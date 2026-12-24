# RAC y Clusterware 19c
## Alcance y cuándo cargar
Cargar ante problemas de clúster, nodo caído o expulsado, recursos CRS, OCR, voting files, SCAN, VIP, servicios, interconnect, waits `gc`, o para detener, arrancar o parchear un nodo. Usar junto con [instrucciones base](instrucciones_base_oracle.md).

Fuera de alcance: instalación, alta y baja de nodos, upgrade, conversión a RAC, cambio de red, administración de ASM y Data Guard.

## Antes de actuar
Usuarios: `grid` (propietario de Grid Infrastructure), `oracle` (propietario de la base), `root`. Ejecuta `crsctl`, `ocrcheck` y `ocrconfig` desde el `bin` del Grid home.
```bash
olsnodes -n -s -t                        # grid: nodos, número, estado y pin
crsctl check cluster -all                # grid: CSS, CRS y EVM en todos los nodos
crsctl status resource -t                # grid: recursos y estado
crsctl query crs activeversion -f        # grid: versión, estado de upgrade/rolling y parche
srvctl status database -db <db> -verbose # oracle
```
- Guarda la salida de `crsctl status resource -t` antes de cualquier cambio; es la referencia para verificar.
- RAC se licencia aparte. AWR, ADDM y ASH exigen Diagnostics Pack.
- No uses `-init` en `crsctl` salvo en la restauración de OCR descrita abajo o por indicación de Oracle Support.
- Administra recursos `ora.*` con `srvctl`; usa `crsctl` para el stack y el diagnóstico.

## Estado del clúster y recurso OFFLINE

**Diagnóstico** (solo lectura)
```bash
crsctl check crs                              # grid: stack local (OHAS, CRS, CSS, EVM)
crsctl config crs                             # root: autoarranque de OHAS
crsctl status resource <recurso> -f           # grid: atributos y estado completo
crsctl status resource <recurso> -dependency  # grid: de qué depende
srvctl config database -db <db>               # oracle
srvctl status nodeapps                        # grid
```

**Interpretación**
- Compara `TARGET` y `STATE`: target ONLINE con estado OFFLINE indica fallo; ambos OFFLINE suele ser una detención deliberada.
- Revisa primero las dependencias (ASM, disk group, red, VIP): un recurso dependiente no arranca solo.
- El motivo está en el `alert.log` de Clusterware.

**Acción** (modifica estado): corrige la causa e inicia con el comando específico (`srvctl start instance`, `start service`, `start vip`, `start scan_listener`).

**Verificación:** `crsctl status resource -t` comparado con la salida guardada. **Rollback:** el `stop` equivalente, solo si el recurso estaba detenido a propósito.

## Logs y recolección de diagnóstico

**Diagnóstico** (solo lectura, `grid` o `root`)
- ADR de Clusterware: `$ORACLE_BASE/diag/crs/<host>/crs/` (`ORACLE_BASE` de Grid).
  - `trace/alert.log`: primer lugar a revisar.
  - `trace/*.trc`: trazas por daemon (por ejemplo `ohasd.trc`); las rotadas llevan sufijo `_n` y el número mayor es la más reciente.
  - `incident/`: trazas de incidentes.
- `$ORACLE_BASE/crsdata/<host>/output/`: salida estándar y de error de los daemons; revisar cuando fallan muy temprano.
- Cada daemon rota un número fijo de archivos: copia las trazas pronto tras el incidente.
```bash
diagcollection.pl --collect --crs      # root, en <Grid_home>/bin; recolecta para el SR
cluvfy comp healthcheck -collect cluster -bestpractice -html   # grid
```

**Interpretación:** los mensajes del `alert.log` están documentados; el texto de las trazas no, y sirve sobre todo a Oracle Support.

**Acción:** la recolección no cambia el clúster, pero consume CPU y disco; comprueba espacio antes.

**Verificación:** existen los archivos generados. **Rollback:** no aplica.

## Nodo expulsado o reiniciado

**Diagnóstico** (solo lectura)
```bash
olsnodes -n -s -t                 # grid, desde un nodo sobreviviente
crsctl get css misscount          # grid: valor local (por defecto 30 s)
crsctl get css disktimeout        # grid: por defecto 200 s
crsctl query css votedisk         # grid
cluvfy comp nodecon -n all -verbose    # grid: conectividad entre nodos
cluvfy comp clocksync -n all -verbose  # grid: sincronía de reloj
```
Alinea por hora los `alert.log` de Clusterware de todos los nodos, el `alert.log` de las instancias y los logs del sistema operativo.

**Interpretación**
- Pérdida de heartbeat de red: investigar interconnect, NIC, switch y saturación de CPU o memoria.
- Pérdida de acceso a voting files: investigar almacenamiento, multipath y ASM.
- Cluster Health Monitor (CHM) conserva métricas del SO para analizar el momento del fallo.
- Ante un corte de interconnect, qué nodo sobrevive puede depender del peso configurado (server weight).

**Acción:** corregir la red, el almacenamiento o los recursos. No cambies `misscount`, `disktimeout` ni `reboottime` sin indicación de My Oracle Support (rollback de un cambio así: `crsctl unset css <parámetro>`, `root`).

**Verificación:** `crsctl check cluster -all` y estabilidad en el `alert.log`. **Rollback:** no aplica al diagnóstico.

## Nodo o stack que no arranca

**Diagnóstico** (solo lectura)
```bash
crsctl check crs            # grid o root
crsctl config crs           # root: ¿autoarranque deshabilitado?
crsctl query css votedisk   # grid, desde un nodo sano
ocrcheck -local             # root: integridad del OLR (registro local)
ocrcheck                    # root: integridad del OCR
```

**Interpretación:** sigue el orden OHAS → CSS → CRS y detente en el primero caído.
- Falla OHAS: autoarranque, OLR, `ohasd.trc`.
- Falla CSS: voting files, interconnect, hora.
- Falla CRS: OCR, ASM y su disk group.

**Acción** (modifica estado; `root`):
```bash
crsctl start crs -wait      # nodo local, mostrando el progreso
crsctl enable crs           # solo si el autoarranque estaba deshabilitado por error
```

**Verificación:** `crsctl check crs` y `crsctl status resource -t`. **Rollback:** `crsctl stop crs`; `crsctl disable crs`.

## OCR y OLR

**Diagnóstico** (solo lectura)
```bash
ocrcheck                                   # root: integridad y ubicaciones
ocrconfig -showbackup                      # root: respaldos automáticos y manuales
ocrconfig -local -showbackup manual        # root: respaldos del OLR
ocrdump -backupfile <archivo>              # root: inspecciona un respaldo
```

**Interpretación**
- Hay respaldos automáticos del OCR cada cuatro horas, más diarios y semanales.
- Si falla un recurso, reinícialo antes de pensar en restaurar. Si `ocrcheck` falla, fallaron el OCR y sus espejos.
- Si el OCR está en ASM y el disk group no monta, primero recupera el disk group.
- Si un nodo no arranca con `CLSD-1009` y `CLSD-1011`, compara su `ocr.loc` con el de un nodo sano; si difiere, `ocrconfig -repair`. No uses `ocrconfig -overwrite` sin Support: puede perder cambios del OCR.

**Acción: respaldo previo a cambios** (`root`, stack arriba; no altera la configuración)
```bash
ocrconfig -manualbackup
ocrconfig -local -manualbackup
ocrconfig -export <archivo>      # exportación lógica; no sirve para -restore
```

**Acción: ubicaciones del OCR** (modifica configuración; `root`)
```bash
ocrconfig -add +<DG>
ocrconfig -replace <actual> -replacement <nueva>
ocrconfig -delete <ubicación>    # debe quedar al menos otra en línea
```
Rollback: la operación inversa (`-delete` de la agregada, `-add` de la quitada).

**Acción: restaurar el OCR** (destructivo, detiene **todo** el clúster; pedir confirmación; se pierden los cambios posteriores al respaldo; no hay vuelta automática)

Para OCR en ASM, Linux:

1. `olsnodes`; luego, en todos los nodos, `crsctl stop crs` (con `-f` si falla por corrupción). `root`.
2. En un solo nodo: `crsctl start crs -excl -nocrs`.
3. `crsctl status resource ora.crsd -init`; si corre, `crsctl stop resource ora.crsd -init`.
4. Asegura que el disk group existe y está montado. Si está corrupto, hay que recrearlo: consulta el libro y Support antes, porque exige eliminarlo.
5. `ocrconfig -restore <respaldo>` y `ocrcheck`.
6. `crsctl stop crs -f` en ese nodo.
7. En los demás nodos: `ocrconfig -repair -replace <actual> -replacement <destino>` si cambió la ubicación.
8. `crsctl start crs` en todos.

**Restaurar el OLR** (nodo local, `root`): `crsctl stop crs` → `ocrconfig -local -restore <archivo>` → `ocrcheck -local` → `crsctl start crs`, y luego `cluvfy comp olr`.

**Verificación:** `ocrcheck`, `cluvfy comp ocr -n all -verbose`, `crsctl status resource -t`.

## Voting files

**Diagnóstico** (solo lectura, `grid`): `crsctl query css votedisk` (estado, FUID, ruta, disk group) y `cluvfy comp vdisk -n all`.

**Interpretación:** todo estado distinto de `ONLINE` requiere revisar el disco y el disk group antes de que caiga otro.

**Acción** (modifica estado; pedir confirmación; `root`)
- En ASM: `crsctl replace votedisk +<DG>` (el disk group debe existir).
- Fuera de ASM: `crsctl add css votedisk <ruta>` y después `crsctl delete css votedisk <FUID>`.
- Todos perdidos: restaurar primero el OCR si también falta; en un solo nodo `crsctl start crs -excl`, reemplazar o agregar, `crsctl stop crs -f`, `crsctl start crs`.

**Verificación:** `crsctl query css votedisk`. **Rollback:** `replace` hacia el destino anterior si sigue sano; con todos perdidos no hay rollback.

## SCAN y VIP

**Diagnóstico** (solo lectura, `grid`)
```bash
srvctl config scan
srvctl config scan_listener
srvctl status scan -verbose
srvctl status scan_listener -verbose
srvctl config vip -node <nodo>
srvctl status vip -node <nodo> -verbose
cluvfy comp scan -verbose
```

**Interpretación:** una VIP ejecutándose en otro nodo indica que su nodo de origen o su red pública fallaron. Problemas de resolución de nombres del SCAN se revisan en DNS o GNS.

**Acción** (modifica estado; corta conexiones nuevas durante el movimiento)
```bash
srvctl start scan_listener -scannumber <n>                     # grid
srvctl relocate scan_listener -scannumber <n> -node <nodo>     # grid
srvctl relocate scan -scannumber <n> -node <nodo>              # grid
srvctl start vip -node <nodo>                                  # grid o root
```

**Verificación:** `status` correspondiente y una conexión de prueba por SCAN. **Rollback:** `relocate` de vuelta al nodo original.

## Servicios

**Diagnóstico** (solo lectura)
```bash
srvctl config service -db <db> -service <srv>   # oracle
srvctl status service -db <db> -verbose         # oracle
```
```sql
SELECT inst_id, name FROM gv$active_services ORDER BY name, inst_id;
SELECT inst_id, service_name, COUNT(*) FROM gv$session GROUP BY inst_id, service_name;
```

**Interpretación:** compara instancias preferidas y disponibles con la ubicación real; un servicio desplazado no necesariamente vuelve solo.

**Acción** (modifica estado; `oracle`)
```bash
srvctl start service -db <db> -service <srv>
srvctl relocate service -db <db> -service <srv> -oldinst <i1> -newinst <i2> -drain_timeout <s>
srvctl stop service -db <db> -service <srv> -instance <inst> -drain_timeout <s>
```
- `relocate` usa `-oldinst/-newinst` en bases administrator-managed y `-currentnode/-targetnode` en policy-managed.
- `stop` sin `-force` no desconecta las sesiones existentes. `-force -stopoption IMMEDIATE` las desconecta: pedir confirmación; las sesiones cortadas no se recuperan con rollback.

**Verificación:** `status service` y distribución en `gv$session`. **Rollback:** `relocate` inverso o `start service`.

## Interconnect

**Diagnóstico** (solo lectura)
```bash
oifcfg getif                              # grid: redes public y cluster_interconnect
oifcfg iflist -p -n                       # grid: interfaces y subredes del SO
cluvfy comp nodecon -n all -verbose       # grid
```
```sql
SELECT * FROM gv$cluster_interconnects;
SELECT * FROM v$configured_interconnects;
SHOW PARAMETER cluster_interconnects
```

**Interpretación**
- Ninguna instancia debe usar la red pública (`is_public`) para el tráfico entre nodos.
- Direcciones `169.254.*` son HAIP, el esquema normal con interfaces privadas redundantes.
- Oracle desaconseja fijar `cluster_interconnects`, salvo casos concretos.

**Acción:** escalar a red o SO con la evidencia. El cambio de red privada con `oifcfg` requiere parar Clusterware en todos los nodos y queda fuera de este módulo.

**Verificación:** repetir `nodecon` y medir de nuevo los waits `gc`. **Rollback:** no aplica al diagnóstico.

## Waits `gc`

**Diagnóstico** (solo lectura, sin packs)
```sql
SELECT inst_id, event, p1 file_no, p2 block_no, sql_id, COUNT(*) sesiones
FROM gv$session
WHERE wait_class = 'Cluster'
GROUP BY inst_id, event, p1, p2, sql_id
ORDER BY sesiones DESC;

SELECT sql_id, cluster_wait_time, executions
FROM v$sqlarea
ORDER BY cluster_wait_time DESC FETCH FIRST 15 ROWS ONLY;
```
Histórico: ADDM y AWR (**Diagnostics Pack**) o Statspack nivel 7.

**Interpretación**

| Evento | Lectura |
| --- | --- |
| `gc cr/current block 2-way`, `3-way` | Transferencia normal; si sube la latencia, revisar CPU e interconnect |
| `gc cr/current grant 2-way` | Bloque no está en ninguna caché; suele ligarse a I/O o a inserciones masivas |
| `gc cr/current block busy`, `gc buffer busy acquire/release` | Contención de bloques calientes o redo lento en la instancia remota |
| `gc cr/current block congested` | Carga o saturación de CPU |

Que `gc` encabece el tiempo de espera no implica por sí solo un problema; confirma que empeoró la respuesta.

**Acción:** ajustar el SQL y los objetos calientes, revisar redo y CPU, o separar la carga por servicios. Cada cambio lleva su propio plan y rollback.

**Verificación:** mismos eventos y latencias con carga comparable. **Rollback:** no aplica al diagnóstico.

## Parada y arranque de un nodo

**Diagnóstico** (solo lectura): estado guardado, servicios que solo existen en ese nodo y capacidad de los nodos restantes.

**Acción** (modifica estado; corta servicio; pedir confirmación)
```bash
srvctl stop instance -db <db> -node <nodo> -drain_timeout <s> -failover   # oracle, por cada base
crsctl stop crs                                                           # root, en ese nodo
# mantenimiento
crsctl start crs -wait                                                    # root
srvctl start instance -db <db> -node <nodo>                               # oracle
```
- Detén las instancias con `srvctl` antes: `crsctl stop crs` puede cerrarlas como `SHUTDOWN ABORT`, con recuperación de instancia al arrancar.
- Lo que detengas con `srvctl` debes arrancarlo a mano después.
- `crsctl stop crs -f` detiene todo sin condiciones: solo con confirmación expresa.
- Clúster completo: `crsctl stop cluster -all` y `crsctl start cluster -all` (`root`). Para todos los nodos usa esto, no `stop crs` uno a uno, para evitar reubicaciones.
- Flex ASM: antes de parar el stack verifica que quede ASM disponible para los nodos activos.

**Verificación:** comparar `crsctl status resource -t` con la salida guardada; devolver los servicios a su instancia. **Rollback:** ejecutar el arranque (instancias y servicios originales).

## Parcheo rolling (nivel operativo)
Los dos libros no traen el procedimiento completo de aplicación: usa el README del parche y My Oracle Support.

**Diagnóstico** (solo lectura, `grid`)
```bash
crsctl query crs activeversion -f
crsctl query crs softwarepatch
crsctl query crs releasepatch
cluvfy stage -pre patch
```

**Interpretación:** `activeversion` muestra el estado de rolling; el nivel de parche activo no avanza hasta completar todos los nodos.

**Acción** (modifica estado; `root` salvo indicación; un nodo cada vez)
- `rootcrs.pl -prepatch` y `-postpatch` orquestan el modo rolling en cada nodo.
- No ejecutes a mano `crsctl start rollingpatch` ni `crsctl stop rollingpatch` sin Oracle Support. Excepción: [Clusterware no arranca y hay que parchear](instalacion_actualizacion_reglas.md#clusterware-no-arranca-y-hay-que-parchear).
- Para el database home: `srvctl stop home -oraclehome <home> -statefile <archivo> -node <nodo>` y, al terminar, `srvctl start home` con el mismo archivo.
- Parar **todo** el clúster durante el proceso hace perder el modo rolling.

**Verificación:** `activeversion -f` con el mismo nivel en todos los nodos, `cluvfy stage -post patch`, recursos ONLINE. **Rollback:** el que indique el README del parche; si no existe, decláralo antes de empezar. Respalda OCR, OLR y el home previamente.

## Referencias
- *Oracle Clusterware Administration and Deployment Guide*, 19c, E95727-14: capítulos 1, 2 y 5; apéndices A (CVU), D (OIFCFG), E (CRSCTL), I (utilidades OCR) y J (diagnóstico).
- *Oracle Real Application Clusters Administration and Deployment Guide*, 19c, E95728-11: capítulos 3, 5 y 14; apéndice A (SRVCTL).
