# Plan de integración de academia

Fecha: 2026-10-31. Estado de esta entrega: APLICADO_VALIDADO_ESTATICAMENTE.

## Alcance aprobado

Integrar los once módulos MTI; trasladar las instrucciones de notebooks a `academia/notebooks/`; crear `evaluacion-cruzada-tesis`; actualizar routers y referencias activas. Conservar contenido especializado y contexto histórico. No compactar módulos, corregir dominios vecinos, instalar en perfiles, publicar ni ejecutar revisiones sobre una tesis real como parte de esta integración.

## Preparación y ejecución

1. Abrir la raíz de `gen-ai-skills` desde una sesión con escritura. Leer AGENTS y revisar `git status --short`. Este parche se preparó leyendo archivos locales; no se pudo verificar el índice Git original por sus permisos. Preservar cambios ajenos.
2. Cotejar el inventario y SHA-256 del manifiesto con el origen actual. Detener si cambia un archivo, existe un destino nuevo o falta una entrada. El parche conserva 35 archivos del origen, su README original como procedencia y los ocho archivos anteriores de academia bajo notebooks.
3. Ejecutar `git apply --check -- <ruta-del-parche>` desde la raíz. Si el resultado no es limpio, no usar --reject ni forzar: regenerar la acción afectada preservando los cambios actuales. Aplicar únicamente este parche después del check.
4. Revisar `git diff --check` y el diff; los traslados de notebooks no deben cambiar su contenido. Verificar los once módulos MTI y las referencias del router, la skill y el prompt. Los históricos conservan sus rutas antiguas como evidencia del momento original.
5. Validar frontmatter, YAML, enlaces locales y el prompt autocontenido. Comprobar que la preparación no transfiere decisiones y que no se presenta una revisión parcial como lectura completa. Las pruebas sintéticas del candidato no acreditan eficacia sobre una tesis real ni ejecución en Gemini o Claude.
6. Antes de retirar el origen, comparar SHA-256 final de cada destino con el manifiesto y verificar su procedencia. Mover el directorio de origen completo al respaldo fechado, comprobando previamente que ambas rutas absolutas resuelven dentro de `gen-ai-skills-root` y que el destino no existe. Usar Move-Item -LiteralPath en PowerShell; no hacer eliminación recursiva. Registrar resultado real. La fuente canónica pasa a ser gen-ai-skills y el respaldo queda histórico.

## Criterios de aceptación

- Academia contiene routers y tres rutas distintas, sin bases acumuladas por defecto.
- Notebooks conserva sus ocho documentos y referencias internas.
- Tesis MTI conserva los once módulos; solo cambia formato y el título histórico de la base, además de su router.
- Los 35 archivos del paquete original tienen destino, y su README original también se preserva.
- La skill independiente admite manuscrito y protocolo neutrales; excluye contexto interno; verifica cobertura completa; identifica avances y pendientes sin fabricar porcentajes o plazos; contrasta únicamente después de recibir informes individuales.
- Ningún archivo fuera del alcance cambia y no se modifican copias de agentes.

## Reversa

Conservar el origen hasta terminar la validación. Ante fallo, detener la retirada y restaurar únicamente las rutas de este parche desde una copia verificada o revertir su diff después de comprobar que no hay ediciones posteriores en esas rutas; no usar reset/clean global ni sobrescribir trabajo ajeno. El respaldo fechado conserva el origen después de su retirada activa.

## Comprobaciones pendientes

Aplicación en el repositorio real, estado Git, retirada física del origen, validación oficial de la skill en su destino y revisión con proveedores externos. Un commit, push o instalación global requiere la autorización aplicable; el parche no los ejecuta. VERSION permanece sin cambios: la incorporación queda en Unreleased hasta decidir una publicación.

## Ejecuci?n observada ? 2026-10-31

- Autorizaci?n: aplicaci?n del parche, reorganizaci?n de academia, integraci?n MTI, creaci?n de evaluaci?n cruzada y archivo del origen solicitados expresamente por el usuario. Se ejecut? el plan existente, sin replantear ni ampliar el alcance.
- Precheck: dominio academia FUNCTIONAL; ra?z Git confirmada. ?nico cambio previo observado: VERSION sin seguimiento, conservado byte a byte. Excepci?n safe.directory limitada a los comandos Git, sin configuraci?n global.
- Preparaci?n: 35/35 archivos de origen inventariados, sin extras ni faltantes; SHA-256 de origen y de los ocho documentos de notebooks coincidentes. Destinos nuevos ausentes y rutas del parche dentro del repositorio. Copia temporal del parche, archivos originales afectados e inventario de hashes conservada fuera del proyecto para reversa.
- Aplicaci?n: git apply --check y git apply finalizaron con c?digo 0. El parche afect? exactamente 59 rutas: 49 altas, siete bajas y tres modificaciones. Las bajas corresponden al traslado de notebooks; su README original tambi?n se conserva en el destino. PLAN.md y manifiesto.json incorporan despu?s este resultado real.
- Preservaci?n: 35/35 hashes de destino y 8/8 hashes de notebooks coincidentes con el manifiesto; contenido normalizado de todos los archivos no adaptados id?ntico. README MTI original preservado; README activo adaptado a rutas nuevas y base MTI con ?nico cambio sustantivo en su t?tulo. Once m?dulos MTI presentes.
- Validaci?n est?tica: UTF-8 sin BOM, LF, newline final para archivos no vac?os y ausencia de espacios finales en todas las rutas aplicadas; git diff --check correcto. Veinte enlaces Markdown activos resueltos, referencias de tablas y rutas relativas de routers verificadas. Rutas antiguas en documentos hist?ricos preservadas deliberadamente.
- Skill: frontmatter y agents/openai.yaml verificados para el subconjunto usado (mapeos, escalares, cadenas y booleanos), campos, tipos, nombre, descripci?n e invocaci?n. El validador oficial quick_validate.py se intent? pero no arranc?: ModuleNotFoundError: No module named 'yaml'. No se instalaron dependencias. El protocolo autocontenido distingue preparaci?n, evaluaci?n y contraste, excluye contexto interno y exige cobertura y dictamen provisional cuando corresponde; comprobaci?n documental, sin ensayo con tesis real.
- Archivo: despu?s de verificar destinos y ambas rutas absolutas dentro de gen-ai-skills-root, Move-Item traslad? el origen completo a respaldo/gen-ai-skills-mgtr-ti_20261031, previamente inexistente. Los 35 hashes del respaldo coinciden con el origen; la ruta activa anterior ya no existe.
- Alcance: archivos ajenos, VERSION y copias de agentes preservados. Sin staging, commit, push, instalaci?n global ni llamadas a proveedores externos. La validaci?n est?tica no acredita eficacia metodol?gica ni funcionamiento en otras plataformas.
