# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 10/12/2026

## Resumen ejecutivo

Comparamos las regiones de RetailAndina con dos bases distintas: **días registrados** y **dólares vendidos**. **Sierra** tiene más días (168, 60.0 %) y algo más de volumen (USD 266,792; 51.8 %), pero **Costa vende más por día**: USD 2,212.36 frente a USD 1,588.05 (+39.3 %). Un «día» es un registro sucursal-día y Sierra tiene 3 sucursales frente a 2 de Costa, por lo que contar días mide cobertura, no desempeño. Para comparar regiones, el reporte debe usar la **venta media por día**.

## 1. Tablas de frecuencia

### Por región
 
| Región | Frecuencia absoluta | Frecuencia relativa |
|:---|---:|---:|
| Sierra | 168 | 0.600 |
| Costa | 112 | 0.400 |
| **Total** | **280** | **1.000** |
 
### Por sucursal
 
| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|:---|---:|---:|
| Quito Norte | 56 | 0.200 |
| Quito Sur | 56 | 0.200 |
| Cuenca | 56 | 0.200 |
| Guayaquil Centro | 56 | 0.200 |
| Guayaquil Norte | 56 | 0.200 |
| **Total** | **280** | **1.000** |
 
Verificación: las absolutas suman 280 y las relativas 1.0 en ambas tablas. La frecuencia de días mide **cuántos registros sucursal-día** hay (cobertura de los datos): Sierra 168 = 3 × 56 y Costa 112 = 2 × 56. **No mide** cuánto se vendió ni cuánto rinde cada día.

## 2. Barras de días

| ![Figura 1. Días de venta por región (base: días)](figuras/barras_dias_region.png) | ![Figura 2. Días de venta por sucursal (base: días)](figuras/barras_dias_sucursal.png) |
|:---:|:---:|
| *Figura 1. Días de venta por región (base: días)* | *Figura 2. Días de venta por sucursal (base: días)* |
 
**Figura 1 (región):** de un vistazo, Sierra registra 168 días y Costa 112; Sierra tiene 1.5 veces los días de Costa (base: días). Aplicamos título con la base, eje Y (Días registrados) y escala fija de 0 a 200 para que la altura sea la magnitud.
 
**Figura 2 (sucursal):** las cinco sucursales tienen exactamente 56 días (20 % cada una), así que el orden por magnitud no distingue entre ellas y la diferencia regional viene solo del número de sucursales. Son barras horizontales por los nombres largos, con eje (Días registrados) desde 0 hasta 60.

## 3. Días vs. volumen

Completa la tabla:

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día (USD) |
|:---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.0 % | 266,792 | 51.8 % | 1,588.05 |
| Costa | 112 | 40.0 % | 247,784 | 48.2 % | 2,212.36 |
| **Total** | **280** | **100 %** | **514,576** | **100 %** | **1,837.77** |

**Más días (base: días):** Sierra, con 168 frente a 112. 
**Más ventas por día (base: dólares por día):** Costa, con USD 2,212.36 frente a USD 1,588.05, es decir 39.3 % más. 
**Por qué no coincide:** los días son registros sucursal-día y Sierra aporta más porque tiene una sucursal más; Costa tiene el 40.0 % de los días pero el 48.2 % del volumen, así que cada día de Costa pesa más en dólares. Contar días y medir dólares responden preguntas distintas.

## 4. Barras de volumen

| ![Figura 3. Volumen de ventas por región (base: dólares)](figuras/barras_volumen_region.png) | ![Figura 4. Volumen de ventas por sucursal (base: dólares)](figuras/barras_volumen_sucursal.png) |
|:---:|:---:|
| *Figura 3. Volumen de ventas por región (base: dólares)* | *Figura 4. Volumen de ventas por sucursal (base: dólares)* |

**Figura 3 (región):** Sierra suma USD 266,792 y Costa USD 247,784, una diferencia de USD 19,008 (7.7 %), mucho menor que la diferencia en días (50 %). Eje «Ventas (USD)» con separador de miles y escala desde 0; las barras van ordenadas de mayor a menor.
 
**Figura 4 (sucursal):** Guayaquil Centro lidera con USD 130,917 (25.4 %), seguida de Guayaquil Norte (116,867), Quito Norte (108,537), Quito Sur (85,784) y Cuenca (72,471). Están ordenadas por magnitud para ver «quién es mayor» y son horizontales por los nombres largos. Las dos sucursales de Costa son las dos primeras; por día, Guayaquil Centro vende USD 2,337.80 y Cuenca USD 1,294.12 (1.8 veces menos).

## 5. Pasteles

| ![Figura 5. Proporción de días por región (base: días)](figuras/pastel_dias_region.png) | ![Figura 6. Participación por sucursal en el volumen (base: dólares)](figuras/pastel_volumen_sucursal.png) |
|:---:|:---:|
| *Figura 5. Proporción de días por región (base: días)* | *Figura 6. Participación por sucursal en el volumen (base: dólares)* |
 
- **Pastel por región (Figura 5):** con solo 2 categorías se lee bien (60.0 % frente a 40.0 %), pero **no aporta nada frente a las barras**: es el mismo dato (168 y 112 días) en otro formato y, además, solo cuenta días, no dólares.
- **Pastel por sucursal (Figura 6):** con 5 categorías **no permite comparar bien**. La porción mayor (25.4 %, ≈ 92°) y la segunda (22.7 %, ≈ 82°) apenas se distinguen a ojo, y la tercera (21.1 %) queda muy cerca; además excede el máximo de 2–4 categorías. En su lugar usaría **barras horizontales ordenadas** (Figura 4), donde la longitud sobre una escala común permite ver las diferencias en USD.

## 6. Interpretación para gerencia

**Costa vende más por día** (USD 2,212.36 frente a USD 1,588.05; base: dólares por día), aunque **Sierra tiene más días** (168 frente a 112; base: días) y un volumen total algo mayor (51.8 % frente a 48.2 %). La respuesta no coincide porque un «día» es un registro sucursal-día y Sierra opera 3 sucursales frente a 2 de Costa: su ventaja en días y en volumen refleja más puntos de venta, no mejor desempeño. Gerencia debería comparar regiones y sucursales con la **venta media por día**, revisar las de menor rendimiento (Cuenca, USD 1,294.12; Quito Sur, USD 1,531.86) y estudiar qué hace Guayaquil Centro (USD 2,337.80). Estos datos no explican las causas de la diferencia; eso requiere información adicional.
## Checklist antes de entregar

- [x] Las tablas cierran en 280 y 1.0.
- [x] Los títulos dicen qué se muestra.
- [x] Los ejes tienen unidades.
- [x] Las barras arrancan en cero.
- [x] Las barras de sucursal están ordenadas y son horizontales.
- [x] El pastel de región tiene una frase de evaluación.
- [x] El pastel de sucursal tiene un diagnóstico.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio.
- [x] Los gráficos están guardados en `figuras/`.
