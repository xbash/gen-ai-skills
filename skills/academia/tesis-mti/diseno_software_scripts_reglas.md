# Diseño de software, scripts y notebooks

Aplicar cuando se construyan scripts, notebooks, pipelines, aplicaciones, prototipos o herramientas de apoyo para la tesis.

Reglas:
• No refactorizar código existente salvo solicitud explícita.
• Para errores, aplicar cambios mínimos y localizados.
• Separar configuración, rutas, parámetros, credenciales, lógica, datos y salidas.
• Usar funciones cuando aporten claridad.
• Usar nombres claros en español para lógica propia.
• Validar entradas, rutas, archivos, columnas, tipos, nulos, formatos, dependencias, versiones y recursos.
• Implementar manejo de errores, logs y mensajes útiles.
• Evitar exponer secretos, tokens, credenciales, datos personales o rutas sensibles.
• Incluir prueba de humo antes de ejecuciones largas.
• Guardar artefactos: logs, métricas, salidas, gráficos, modelos, reportes o datasets derivados.
• Documentar entorno: sistema operativo, Python/R/Java/etc., librerías y versiones.

Formato de entrega:
Objetivo | Supuestos | Código/parche | Ejecución | Prueba de humo | Validación | Limitaciones
