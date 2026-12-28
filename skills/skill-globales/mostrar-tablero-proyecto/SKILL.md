---
name: mostrar-tablero-proyecto
description: Genera un tablero Kanban en HTML para revisar las tareas de un proyecto en el navegador, a partir de docs/seguimiento/BOARD.md y del historial de Git. Muestra la sesión de hoy y las columnas backlog, pendientes, en proceso, bloqueadas y terminadas. Usar cuando se pida ver, abrir, generar o actualizar el tablero visual, el kanban o el estado de las tareas en HTML. No usar para crear, mover o cerrar tareas (enfocar-tareas-proyecto).
---

# Mostrar tablero de proyecto

## Objetivo

Dar una vista del trabajo que se pueda revisar en el navegador. Las tareas viven en un solo lugar, el tablero `docs/seguimiento/BOARD.md`; el HTML se genera desde ahí y nunca se edita a mano.

Si el proyecto todavía tiene el tablero en `docs/BOARD.md`, el script usa ese. En ambos casos deja `BOARD.html` al lado del tablero; lo que sigue llama `BOARD.md` y `BOARD.html` a esas rutas.

## Procedimiento

1. Fijar la raíz del proyecto y comprobar que existe `BOARD.md`. Si falta, decirlo y proponer crearlo con `enfocar-tareas-proyecto`; no inventar tareas.
2. Si durante la sesión cambió alguna tarea y el tablero no lo refleja, actualizar primero `BOARD.md` con las reglas de `enfocar-tareas-proyecto`.
3. Ejecutar el script de esta skill con Python 3.10 o superior; no necesita paquetes:

   ```text
   python <carpeta de esta skill>/scripts/tablero.py <raíz del proyecto> --abrir
   ```

   Sin `--abrir`, solo genera el archivo.
4. Informar la ruta de `BOARD.html`, el conteo por columna y los avisos que imprima el script.

## Qué muestra

| Columna | Sección de `BOARD.md` |
|---|---|
| Backlog | `## Bandeja` |
| Pendientes | `### Por hacer` |
| En proceso | `### En curso` |
| Bloqueadas | `### Bloqueadas` |
| Terminadas | `### Terminado` y `## Ciclos cerrados` |

- **Sesión de hoy:** tarea en curso, ciclos cerrados hoy, terminadas del ciclo abierto, commits del día en la rama actual y archivos sin commit.
- **Avisos:** más de una tarea en curso, números repetidos, falta de criterio de cierre, motivo o evidencia, y todo texto que no calce con el formato.
- **Terminadas de ciclos anteriores:** aparecen con su detalle si están como subviñetas bajo la línea del ciclo cerrado:

  ```markdown
  ## Ciclos cerrados
  - Ciclo 1 (2026-01-31): <resultado>. 2 tareas terminadas
    - [x] T1 <tarea>. Evidencia: <ruta o commit>
    - [x] T2 <tarea>. Evidencia: <ruta o commit>
  ```

  Al cerrar un ciclo, conservarlas así para no perder el historial.

## Restricciones

- El script solo escribe `BOARD.html`. No hacer commit de ese archivo ni modificar `.gitignore` sin autorización.
- Corregir un aviso cambia `BOARD.md`: hacerlo solo si el dato consta en el proyecto; si no, preguntar.
- El HTML incluye los mensajes de commit y los nombres de archivos sin confirmar. No publicarlo ni enviarlo sin autorización.
- Al modificar el script, ejecutar `python scripts/probar_tablero.py`.
