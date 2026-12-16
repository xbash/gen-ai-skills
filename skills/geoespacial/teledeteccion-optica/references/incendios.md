# Incendios: ignición, fuego activo y área quemada

Complemento de `teledeteccion-optica`. Leer cuando el análisis involucre incendios.

## Distinguir ignición, fuego activo y área quemada
Esta distinción es fundamental para cualquier análisis de incendios. Son tres fenómenos distintos que no deben tratarse como equivalentes:

| Concepto | Qué representa | Fuente típica | Limitación clave |
|---|---|---|---|
| **Ignición** | Inicio del incendio: lugar y momento en que comienza | Registros oficiales (CONAF, SENAPRED) | Precisión espacial y temporal variable; el instante exacto rara vez está registrado |
| **Fuego activo** | Anomalía térmica activa: llama o brasa en el momento de la observación satelital | VIIRS I-Band 375 m, MODIS Fire | No es el instante de inicio; puede corresponder a propagación horas o días después |
| **Área quemada** | Superficie afectada después del evento; tierra que ya ardió | dNBR (Sentinel-2/Landsat), MODIS Burned Area, EFFIS | Representa daño y extensión, no inicio; se construye post-evento |

Usar cada fuente según su naturaleza: ninguna reemplaza directamente a la otra para etiquetar ignición.

## Interpretar VIIRS para fuego activo
VIIRS I-Band 375 m (NASA Earthdata) detecta anomalías térmicas de alta temperatura en la superficie. Atributos disponibles por detección: coordenadas del centroide del pixel, fecha y hora UTC de adquisición, nivel de confianza (low/nominal/high) y FRP (Fire Radiative Power, indicador de intensidad).

Limitaciones relevantes:
- El timestamp es de la pasada del satélite, no del inicio del incendio.
- Un pixel de 375 m puede contener fuego en solo una fracción de su área.
- La nubosidad y el humo denso impiden la detección.
- Una detección puede corresponder a propagación activa, no a la ignición original.
- Fuegos pequeños o de baja intensidad pueden no ser detectados.

Uso metodológico adecuado: evidencia auxiliar para confirmar o contrastar eventos; no asignar automáticamente etiqueta de ignición a partir de una detección VIIRS.

## Área quemada como referencia posterior
Productos de área quemada (dNBR, MODIS Burned Area, EFFIS Rapid Damage Assessment) muestran dónde ardió la vegetación. Sirven para:
- Confirmar la extensión del evento registrado.
- Contrastar con registros oficiales de incendio.
- Construir variables de antecedente de quema (¿ese sector había ardido antes?).

No reemplazan la etiqueta de ignición porque representan el resultado acumulado del incendio, no su punto de inicio.
