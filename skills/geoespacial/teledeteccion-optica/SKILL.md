---
name: teledeteccion-optica
description: "Construir productos ópticos comparables desde imágenes multiespectrales, incluyendo índices de vegetación, condición superficial e indicadores de fuego activo o área quemada. Usar cuando se procesen bandas, máscaras de nubes, composiciones, normalización o índices espectrales. También cuando se necesite interpretar productos de teledetección en contexto de incendios: fuego activo, área quemada o condición de vegetación."
---

# Teledetección óptica

## NO USAR CUANDO
No hay imagen óptica, el producto no está identificado como óptico, o la tarea solo prepara un formato geográfico sin análisis espectral.

## Entradas
Sensor y producto identificados; AOI; período; bandas requeridas; resolución; criterio de nubosidad; objetivo analítico; procedencia y metadatos.

## Workflow

### 1. Identificar fuente y producto
Confirmar que la fuente es óptica y adecuada a la pregunta. Los sensores ópticos capturan energía reflejada en el espectro visible e infrarrojo; no ven a través de nubes ni de humo denso. El humo de incendio puede enmascarar la superficie igual que las nubes.

### 2. Gestionar nubosidad
La nubosidad es el principal problema en teledetección óptica; el humo lo agrava. Para Sentinel-2:
- Usar la banda SCL (Scene Classification Layer) o QA60 para enmascarar nubes y cirros.
- Documentar el porcentaje de píxeles válidos (sin nube ni humo) para el AOI y período.
- Si la cobertura válida es insuficiente, evaluar composición temporal (ej. mediana de imágenes del mes, máximo de NDVI en ventana de 16 días). Documentar el criterio de composición.

### 3. Índices espectrales relevantes
Documentar siempre sensor, bandas y fórmula exacta.

| Índice | Fórmula | Indica |
|---|---|---|
| NDVI | (NIR − Red) / (NIR + Red) | Vigor de la vegetación; valores bajos: suelo desnudo, vegetación seca, área quemada o nieve |
| NDWI | (Green − NIR) / (Green + NIR) | Agua en la vegetación y en cuerpos de agua superficiales |
| NDMI | (NIR − SWIR) / (NIR + SWIR) | Humedad de la vegetación; proxy de la condición del combustible |
| NBR | (NIR − SWIR2) / (NIR + SWIR2) | Área quemada: valores bajos o negativos |
| dNBR | NBR_pre − NBR_post | Severidad de la quema; requiere imágenes pre y post de una época similar del año |

Para Sentinel-2: NIR = B8 (10 m) o B8A (20 m), SWIR = B11 (20 m), SWIR2 = B12 (20 m). Usar B8A cuando se combina con SWIR para trabajar a resolución uniforme de 20 m y evitar remuestrear.

### 4. Análisis de incendios
Si la pregunta involucra incendios, leer `references/incendios.md` antes de etiquetar eventos: distingue ignición, fuego activo (VIIRS) y área quemada.

### 5. Validar cobertura y calidad
Verificar: nodata, escala radiométrica, fechas de captura, porcentaje de cobertura válida (sin nube ni humo) y consistencia entre escenas del mismo período.

## Salida
Producto óptico con bandas o índices solicitados, QA de nubosidad y registro de comparabilidad. Para análisis de incendios: distinción documentada entre ignición, fuego activo y área quemada.

## Validaciones
- No asumir que un índice es intercambiable entre sensores sin verificar bandas y fórmula exacta.
- No tratar detecciones VIIRS como ignición exacta.
- No calcular dNBR sin especificar fechas pre y post evento y criterio de selección de imágenes.
- No afirmar disponibilidad de datos sin verificar acceso.
- No combinar productos de distintos sensores como si fueran equivalentes sin justificarlo.
- Productos ALOS no ópticos quedan fuera de esta skill.

## Conocimiento incluido
Landsat, MODIS, Sentinel-2 (bandas, resolución, revisita, nubosidad), VIIRS I-Band 375 m (fuego activo, FRP, confianza); índices NDVI, NDWI, NDMI, NBR, dNBR; bandas de Sentinel-2 para fuego (B8A, B11, B12); composición temporal; SCL/QA60; distinción ignición/fuego activo/área quemada; EFFIS como referencia de área quemada.

## Checklist
- [ ] Fuente y naturaleza óptica del producto identificadas.
- [ ] AOI, período, bandas y porcentaje de cobertura válida (sin nubes/humo) registrados.
- [ ] Sensor, bandas y fórmula de cada índice documentados.
- [ ] Distinción entre ignición, fuego activo y área quemada declarada y aplicada.
- [ ] VIIRS usado como evidencia auxiliar, no como etiqueta de ignición directa.
- [ ] dNBR calculado con fechas pre/post explícitas y criterio de selección de imágenes.
- [ ] Limitaciones documentadas.
