# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

| Campo | Detalle |
| :--- | :--- |
| **Práctica** | Práctica guiada 4b-bis: Puntos e histogramas (IDSD422 — Estadística y Programación para Ciencia de Datos I) |
| **Estudiante** | Tituaña Pulupa Emily Pauleth · GitHub: `EmiTitu` |
| **Docente** | Christian Suarez |
| **Período académico** | 2026-B |
| **Fecha de entrega** | 23/12/2026 |
| **Repositorio (fork)** | https://github.com/EmiTitu/lab4b-bis-puntos-histogramas |

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 23/12/2026

## Resumen ejecutivo

Las ventas diarias del piloto Express (120 registros del 24/10/2026 al 22/11/2026) promedian 1,868.33 USD y tienen una mediana de 1,731.50 USD, pero unen dos ritmos distintos: fines de semana (mediana 2,470.50 USD) y días laborables (mediana 1,573.50 USD). Un histograma puede mezclar dos grupos: sepáralos antes de interpretar. Antes de ampliar el formato conviene comparar las ventas por tipo de día y revisar tres fechas atípicas: el domingo 15/11 en El Batán (320 USD), el sábado 21/11 en Samborondón (3,781 USD) y el viernes 06/11 en Cumbayá (2,534 USD).

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 (Samborondón, Cumbayá, El Inca, El Batán) |
| Días por tienda | 30 |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 |

Verificación: 4 tiendas × 30 días = 120; 80 laborables + 40 de fin de semana = 120. Tener la misma cobertura en todas las tiendas permite comparar medianas y dispersiones sin sesgos por exposición ni tamaño muestral.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Samborondón | 30 | 2,115.33 | 1,858.00 | 547.47 | 1,566 | 3,781 |
| Cumbayá | 30 | 1,999.33 | 1,780.00 | 456.50 | 1,445 | 2,738 |
| El Inca | 30 | 1,788.97 | 1,589.50 | 440.37 | 1,274 | 2,558 |
| El Batán | 30 | 1,569.70 | 1,482.00 | 503.36 | 320 | 2,472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1,583.09 | 1,573.50 | 242.69 | 1,025 | 2,534 |
| Fin de semana | 40 | 2,438.82 | 2,470.50 | 473.28 | 320 | 3,781 |
| **Todos** | 120 | 1,868.33 | 1,731.50 | 525.93 | 320 | 3,781 |

Samborondón tiene la mediana más alta (1,858.00 USD). Entre fin de semana y laborable hay 897.00 USD de separación (2,470.50 frente a 1,573.50 USD). La mediana es más estable frente a los días atípicos: en El Batán los 320 USD bajan la media a 1,569.70 USD y en Samborondón los 3,781 USD la elevan a 2,115.33 USD.

## 3. Gráfico de puntos

<table>
<tr>
<td align="center"><img src="figuras/puntos_ventas_tienda.png" width="340"><br><sub>Figura 1. Ventas diarias por tienda (un punto por día).</sub></td>
<td align="center"><img src="figuras/puntos_ventas_tipo_dia.png" width="340"><br><sub>Figura 2. Ventas diarias por tienda y tipo de día.</sub></td>
</tr>
</table>

- **Por tienda:** se observa una caída escalonada de medianas desde Samborondón (1,858.00 USD) hasta El Batán (1,482.00 USD). Samborondón es la más dispersa (desv. est. 547.47 USD) y El Batán muestra un domingo aislado muy bajo (320 USD). Un gráfico de barras con promedios escondería la superposición entre tiendas, la dispersión diaria y ese extremo de 320 USD.
- **Por tipo de día:** los fines de semana se concentran entre 1,906 y 2,738 USD, con dos días muy altos (3,377 y 3,781 USD) y uno muy bajo (320 USD); los laborables van de 1,025 a 1,965 USD, salvo un viernes alto de 2,534 USD.

**Reglas aplicadas:** un punto por observación · jitter reproducible (`seed = 7`, `±0.16`) · transparencia (`alpha = 0.65`) · tiendas ordenadas por mediana · títulos descriptivos · ejes con unidades.

## 4. Histogramas y elección de intervalos

<table>
<tr>
<td align="center"><img src="figuras/hist_bins10.png" width="225"><br><sub>Figura 3. 10 intervalos.</sub></td>
<td align="center"><img src="figuras/hist_bins20.png" width="225"><br><sub>Figura 4. 20 intervalos (elegido).</sub></td>
<td align="center"><img src="figuras/hist_bins40.png" width="225"><br><sub>Figura 5. 40 intervalos.</sub></td>
</tr>
</table>

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Intervalos de unos 346 USD; conteos `[1, 0, 16, 42, 23, 11, 25, 0, 1, 1]` | Se insinúan los dos grupos, pero el valle (11 días) casi no se distingue y se pierde detalle |
| 20 | Intervalos de unos 173 USD; conteos `[1, 0, 0, 0, 4, 12, 16, 26, 13, 10, 4, 7, 15, 10, 0, 0, 0, 1, 0, 1]` | Valle de 4 días y 7 tramos vacíos por colas extremas, pero conserva forma y grupos |
| 40 | Intervalos de unos 87 USD; conteos `[1, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 9, 1, 15, 13, 13, 9, 4, 8, 2, 2, 2, 3, 4, 9, 6, 5, 5, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]` | 17 tramos vacíos y exceso de ruido (máximo 15 días por tramo) |

**Bins elegidos:** 20 · **Justificación con conteos:** conserva las dos concentraciones principales (pico de 26 días y segundo bloque de 15 días) bajo los mismos límites `[320, 3781]`, evitando el colapso de 10 intervalos y los 17 ceros de 40 intervalos.

El promedio general (1,868.33 USD) queda 136.83 USD por encima de la mediana (1,731.50 USD), sobre todo porque se mezclan dos grupos: los fines de semana, un tercio de los días, tienen una mediana 897 USD más alta que los laborables y empujan la media hacia arriba. Dentro de cada grupo, media y mediana casi coinciden (1,583.09 y 1,573.50 en laborables; 2,438.82 y 2,470.50 en fin de semana). Un solo día de 3,781 USD mueve la media unos 16 USD.

## 5. Histograma por tipo de día

<p align="center"><img src="figuras/hist_por_tipo_dia.png" width="480"><br><sub>Figura 6. Histograma por tipo de día (mismos intervalos y escala).</sub></p>

Cada grupo por separado tiene un solo pico. Con los mismos 20 intervalos y escala común, los laborables (n = 80, desv. est. 242.69 USD) se concentran cerca de 1,573.50 USD y los fines de semana (n = 40, desv. est. 473.28 USD) se desplazan hacia 2,470.50 USD. Un histograma puede mezclar dos grupos: sepáralos antes de interpretar; la bimodalidad global es resultado de mezclar ambos grupos.

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| 2026-11-15 | Dom | El Batán | Fin de semana | 320 | Posible cierre parcial, apagón, falla de caja o error de registro |
| 2026-11-21 | Sáb | Samborondón | Fin de semana | 3,781 | Posible promoción, evento local o mayor afluencia, por confirmar con la tienda |
| 2026-11-06 | Vie | Cumbayá | Laborable | 2,534 | Posible promoción, evento local o mayor afluencia, por confirmar con la tienda |

Un monto de 2,534 USD puede parecer normal frente al total global (hasta 3,781 USD), pero dentro de los laborables (mediana 1,573.50 USD, desv. est. 242.69 USD) es un extremo superior claro. A la inversa, valores altos en el global como 2,738 USD en Cumbayá o 2,558 USD en El Inca resultan normales dentro de la franja de fin de semana.

## 7. Interpretación para gerencia

Las ventas diarias del piloto forman dos grupos: los laborables, con mediana de 1,573.50 USD y poca dispersión (desv. est. 242.69 USD) y los fines de semana, con mediana de 2,470.50 USD (897 USD más). Por eso el histograma general muestra dos picos y la media (1,868.33 USD) no representa a ninguno de los dos. Se salen del patrón el domingo 15/11 en El Batán (320 USD), el sábado 21/11 en Samborondón (3,781 USD) y el viernes 06/11 en Cumbayá (2,534 USD, muy alto para un laborable). Antes de escalar el formato, gerencia debería analizar laborables y fines de semana por separado y verificar esas tres fechas con las tiendas. Con 4 tiendas y 30 días, esto describe el piloto y no proyecta.

## 8. Declaración de uso de IA:
 Usé Gemini para apoyar la revisión de los scripts, ejecuté el código, verifiqué las cifras contra mis resultados y puedo explicar cada parte.