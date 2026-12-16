# Estado global y modelo ejecutor

## Estado global

En ausencia de estados locales, utilizar:

READY_FOR_EXECUTION: no existen bloqueos que impidan ejecutar las acciones necesarias para cumplir el objetivo.

NOT_READY_FOR_EXECUTION: existen bloqueos o decisiones imprescindibles pendientes.

Las acciones P2 diferibles no deben bloquear automáticamente el estado global.

## Modelo ejecutor

El plan será utilizado posteriormente por un modelo ejecutor, posiblemente de menor costo.

No implementar acciones ni seleccionar automáticamente un modelo.

El ejecutor sólo podrá trabajar sobre acciones READY cuyas dependencias estén satisfechas.
