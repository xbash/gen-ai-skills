# Checklist — cambio en Oracle de producción

## Antes

- [ ] Versión, parche, rol, contenedor e instancias confirmados.
- [ ] Impacto, ventana y responsable de aprobar definidos.
- [ ] Respaldo reciente comprobado (no solo programado) o punto de restauración.
- [ ] Efecto sobre standby y sobre las demás instancias revisado.
- [ ] Licencias de las funciones usadas confirmadas.
- [ ] Valor actual registrado (parámetro, configuración, plan).
- [ ] Rollback escrito, o ausencia de rollback aceptada.

## Durante

- [ ] Comandos ejecutados en el destino correcto (`SHOW CON_NAME`, `ORACLE_SID`).
- [ ] Salida guardada; `alert.log` observado.
- [ ] Ante un error no previsto, detenerse antes de seguir.

## Después

- [ ] Servicios, aplicación y jobs verificados.
- [ ] Objetos inválidos y componentes revisados si hubo parche o DDL.
- [ ] Standby sin gap ni errores de aplicación.
- [ ] Puntos de restauración garantizados eliminados cuando ya no se necesiten.
- [ ] Evidencia y cambio documentados.
