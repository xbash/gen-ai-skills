# Fuentes de referencia: ejemplo Chile

Inventario de ejemplo para un estudio de incendios en Chile. Complementa el paso 2 de `analisis-espaciotemporal`.

- **ERA5** (ECMWF Reanalysis v5): reanálisis atmosférico global, grilla ~31 km, frecuencia horaria desde 1940. Variables: temperatura 2m, viento a 10m, humedad relativa, precipitación. Al integrarla a una grilla comunal de 200 m, se requiere interpolación espacial o asignación de valor de celda ERA5 más cercana; documentar la decisión.
- **Sentinel-2**: resolución 10-20 m, revisita ~5 días por satélite (~2-3 días combinado), afectado por nubosidad y humo.
- **VIIRS I-Band 375 m**: detecciones diarias (hasta 2 veces/día) de anomalías térmicas. Timestamp en UTC; convertir a hora local antes de asignar a un día calendario.
- **Registros de incendios (CONAF)**: fecha y localización con precisión variable; pueden incluir hora o solo fecha.
