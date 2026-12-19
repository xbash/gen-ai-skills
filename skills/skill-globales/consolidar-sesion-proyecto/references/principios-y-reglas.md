# Principios y reglas de edición

## Principios

1. Priorizar continuidad operativa por sobre historia de la sesión.
2. Registrar únicamente información que afecte trabajo futuro.
3. Basarse en evidencia verificable del proyecto y de la sesión.
4. No reconstruir hechos desde memoria si existe evidencia local.
5. Mantener un único estado canónico y vigente.
6. Eliminar redundancias y contenido obsoleto.
7. No crear archivos auxiliares, históricos o temporales innecesarios.
8. Los artefactos de continuidad representan estado, no una bitácora histórica.

## Reglas de edición

- Un solo estado vigente: se **reemplaza** lo obsoleto, no se acumula «actualización del día X» encima de lo anterior.
- Lo que se resuelve sale de «pendientes»; lo que deja de ser cierto se corrige o se elimina.
- Lo que no se puede comprobar se rotula «no verificado» o «por confirmar»; no se completa con suposiciones.
- La consolidación se escribe antes de su propio commit y de cualquier envío al remoto. Se registra el último commit verificado y se indica que la consolidación va en el commit siguiente. Un envío pendiente figura como próxima acción, no como estado: no se afirma una situación del remoto que el envío dejará obsoleta (por ejemplo, «N commits sin subir»).
- Cada cifra o afirmación de estado cita, cuando es posible, el archivo o la ejecución que la respalda.
- Se conservan los identificadores existentes (decisiones, tareas, riesgos) tal como figuran en el proyecto.
- Se respeta el formato y el estilo de los artefactos existentes; se modifican sólo las secciones afectadas.
- Se distingue lo confirmado de lo simulado, provisional o propuesto.
- No se registran secretos, credenciales, datos personales ni textos extensos copiados de documentos.
