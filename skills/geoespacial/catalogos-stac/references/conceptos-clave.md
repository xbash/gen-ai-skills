# Conceptos clave de STAC

**STAC (SpatioTemporal Asset Catalog)**: estándar OGC para describir activos geoespaciales con metadatos espaciales y temporales. Permite buscar, filtrar y acceder a datos raster, vector y tabular de forma uniforme.

Componentes del modelo STAC:
- **Item**: unidad mínima; describe un activo (imagen, capa) con su extensión espacial, intervalo temporal, propiedades y links a los archivos (assets). Cada asset tiene un tipo MIME (image/tiff, application/geo+json, etc.).
- **Collection**: agrupa Items relacionados bajo una descripción común (ej. todas las escenas Sentinel-2 de un área).
- **Catalog**: contenedor raíz que organiza Collections e Items; puede ser estático (archivos JSON) o dinámico (API STAC).

**Relación con otros formatos**:
- COG (Cloud Optimized GeoTIFF): formato recomendado para assets raster en un Item STAC; permite acceso parcial por HTTP.
- GeoParquet: formato recomendado para assets tabulares con geometría.
- Un Item STAC describe el activo; COG o GeoParquet son el activo mismo.
