# Skills globales

Skills que todo agente o LLM de trabajo debe tener disponibles, sin importar la herramienta con que se inició una sesión. Esta carpeta es la **fuente única**; las copias en el perfil de usuario y en cada proyecto son instalaciones derivadas.

## Contenido

| Skill | Función |
|---|---|
| `descubrir-definir-proyecto` | Define una idea, revisa un cambio de alcance o valida una definición, mediante entrevista en solo lectura |
| `retomar-sesion-proyecto` | Recupera el contexto operativo de un proyecto (solo lectura) |
| `enfocar-tareas-proyecto` | Tablero de trabajo en `docs/seguimiento/BOARD.md` (o `docs/BOARD.md` si el proyecto aún lo tiene ahí): un objetivo por ciclo, pocas tareas, una en curso y bandeja para lo nuevo |
| `mostrar-tablero-proyecto` | Genera `BOARD.html` junto al tablero: un Kanban para revisar en el navegador, desde el tablero y el historial de Git |
| `alinear-rectores-proyecto` | Detecta y alinea los demás archivos rectores con los cambios, antes de consolidar |
| `consolidar-sesion-proyecto` | Registra una decisión aprobada o prepara los tres documentos de continuidad para el cierre |
| `planificar-cambios` | Genera planes atómicos y verificables, sin implementar |
| `ingenieria-software` | Adaptador del dominio rector `skills/ingenieria-software/` |
| `auditoria-software` | Auditoría técnica de solo lectura |
| `auditar-contratos-proyecto` | Auditoría documental de contratos y gobernanza |
| `precheck-publica-repo` | Revisión previa a publicar un repositorio |
| `extraer-base-proyecto` | Extrae los fundamentos verificables de un proyecto para reiniciarlo sin heredar soluciones previas |

## Cuándo activar cada skill

Elige por la petición y la evidencia disponible. Las transiciones de esta tabla son independientes y pueden omitirse.

| Solicitud o condición | Acción |
|---|---|
| Idea con objetivos abiertos, cambio de alcance incierto o validación conceptual solicitada | Usar descubrimiento en INICIAR, REVISAR o VALIDAR. Leer primero lo que el proyecto ya resolvió. |
| Cargar el contexto y las decisiones de un proyecto al reanudarlo o cambiar de agente | Usar `retomar-sesion-proyecto` en lectura. |
| Enfocarse durante el trabajo: definir el objetivo de la sesión, cerrar tareas y anotar las nuevas | Usar `enfocar-tareas-proyecto`. Escribe solo en el tablero (`docs/seguimiento/BOARD.md`). |
| Ver las tareas del proyecto en un tablero visual | Usar `mostrar-tablero-proyecto`. Escribe solo `BOARD.html`, junto al tablero (`docs/seguimiento/` o `docs/`); requiere Python 3.10 o superior. |
| Diseñar un cambio suficientemente definido | Usar `planificar-cambios` y el contrato de planificación local. |
| Ejecutar un plan aprobado o una corrección acotada ya definida | Usar `ingenieria-software` dentro de lo autorizado. Reabrir solo la decisión que impide avanzar. |
| Evaluar pertinencia y coherencia de documentos / auditar comportamiento técnico | Elegir `auditar-contratos-proyecto` para documentos o `auditoria-software` para código. Un hallazgo puede justificar una propuesta posterior. |
| Contrastar rectores con cambios concretos | Usar `alinear-rectores-proyecto` en DETECTAR. Para APLICAR, identificar rectores y cambios autorizados. |
| Registrar un acuerdo aprobado / transferir la sesión | Usar `consolidar-sesion-proyecto` en PUNTUAL o COMPLETA respectivamente. |
| Preparar la publicación de un repositorio | Usar `precheck-publica-repo` dentro del alcance solicitado. Publicar requiere una instrucción propia. |

Una consulta breve o una corrección localizada puede resolverse directamente. Una recomendación de otra skill es una sugerencia de continuidad. La activación respeta la política del agente y la autorización de la tarea.

## Flujo

1. Probar y ajustar la skill en `~/.claude/skills` o `~/.codex/skills`.
2. Una vez aprobada, copiarla a esta carpeta (`skills/skill-globales/<nombre>/`).
3. Sincronizar desde el repo:

```powershell
# En un proyecto: crea .agents\skills, .claude\skills y .gemini\skills en su raíz
.\sincronizar_skills_en_proyecto.ps1 -Proyecto C:\ruta\al\proyecto -WhatIf   # muestra qué copiaría
.\sincronizar_skills_en_proyecto.ps1 -Proyecto C:\ruta\al\proyecto           # copia las nuevas; omite con aviso las que difieren
.\sincronizar_skills_en_proyecto.ps1 -Proyecto C:\ruta\al\proyecto -Force    # guarda la versión anterior completa y reemplaza las que difieren

# En el perfil de usuario (~\.claude\skills y ~\.agents\skills)
.\sincronizar_skills_en_proyecto.ps1
```

Solo se copian los directorios que contienen `SKILL.md`. El script no borra skills ajenas en los destinos.

Con `-Force`, cada sustitución deja la instalación anterior, incluidos archivos locales exclusivos y ocultos, en `<destino>/.skill-sync/<id>/<skill>/`. El script muestra la ruta exacta. Prepara la copia entrante y verifica sus archivos con SHA-256 antes de reemplazar. `-WhatIf -Force` permite revisar el alcance sin escribir. Para recuperar una versión, mueve la instalación actual a una carpeta aparte y devuelve el directorio respaldado a su ruta anterior. Revisa los respaldos antes de compartir o versionar el destino, ya que pueden contener material local.

En el perfil de usuario, Gemini CLI descubre la copia de `~/.agents/skills/` que ya instala el comando sin parámetros. Si prefieres exclusivamente la ruta propia de Gemini, utiliza `-Destinos "$HOME/.gemini/skills"`. Este parámetro reemplaza todos los destinos predeterminados. En un proyecto se mantienen las tres ubicaciones históricas. Dentro del mismo nivel, Gemini da prioridad al alias `.agents/skills/`. Comprueba lo que tu sesión descubrió con `/skills reload` y `/skills list`. [Documentación de Gemini CLI](https://geminicli.com/docs/cli/skills/)

## Dónde lee cada agente (documentación oficial, consultada 2026-10-22)

| Agente | Proyecto | Usuario |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Gemini CLI | `.gemini/skills/` o `.agents/skills/` | `~/.gemini/skills/` o `~/.agents/skills/` |

Las skills (`SKILL.md`) son agnósticas a la tecnología y no nombran herramientas concretas; solo este README y el script de sincronización mapean rutas por herramienta.

Con el mismo nombre en varios niveles, cada agente resuelve distinto (Claude Code: usuario sobre proyecto; Gemini CLI: proyecto sobre usuario; Codex: no fusiona y muestra ambas). Evita nombres repetidos.

## Agentes sin soporte de skills

Si el agente no carga skills por sí mismo, indícale que lea `skills/skill-globales/retomar-sesion-proyecto/SKILL.md` al iniciar. Esto no está verificado en todas las herramientas.
