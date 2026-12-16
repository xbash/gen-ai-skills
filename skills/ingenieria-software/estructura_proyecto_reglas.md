# Estructura mínima de proyecto

Regla para crear o auditar la estructura de directorios de proyectos de tipo **app**, **web** o **data**.

## Directorios mínimos

Todo proyecto de estos tipos debe tener, como mínimo, en su raíz:

| Directorio | Contenido |
| --- | --- |
| `app/` | Punto de entrada y ensamblado de la aplicación (ejecutables, composición, configuración de arranque). |
| `data/` | Datos del proyecto. Para datasets, subdividir según el ciclo de los datos (por ejemplo `raw/`, `interim/`, `processed/`). |
| `docs/` | Documentación del proyecto. |
| `src/` | Código fuente reutilizable (módulos, librerías, lógica de negocio). |
| `tests/` | Pruebas automatizadas. |
| `logs/` | Registros de ejecución. |
| `prompts/` | Prompts y plantillas de instrucciones usadas con modelos de IA. |
| `input/` | Entradas de una ejecución, distintas de los datos del proyecto. |
| `output/` | Salidas generadas por una ejecución. |
| `images/` | Imágenes y recursos gráficos. |

## Reglas

- Los nombres de la tabla son la convención objetivo: inglés técnico, minúsculas. Los proyectos existentes con nombres distintos (por ejemplo `datos/`, `entrada/`, `salida/`) no se renombran por esta regla; usa `auditar_estructura_directorios.md` para planificar la migración.
- "Mínimo" no excluye otros directorios. Agrega los que el stack o la herramienta exijan (`scripts/`, `config/`, `notebooks/`, `frontend/`, `backend/`, etc.) y conserva los nombres estándar del framework.
- Un directorio vacío se conserva en el repositorio con un marcador (por ejemplo `.gitkeep`).
- `data/`, `input/`, `output/` y `logs/` pueden contener datos voluminosos, sensibles o regenerables: decide por proyecto qué se versiona y qué se excluye; no versiones secretos ni datos personales.
- Si un directorio mínimo no aplica a un proyecto concreto, documenta la excepción y su motivo en `docs/`.
- Distingue `data/` (datos del proyecto, con ciclo de vida propio) de `input/` y `output/` (entradas y salidas de cada ejecución).
