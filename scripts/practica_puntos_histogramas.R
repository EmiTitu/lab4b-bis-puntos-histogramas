# practica_puntos_histogramas.R — Práctica guiada 4b-bis (R)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
#
# Requiere: ggplot2, dplyr.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(
    file.path("figuras", paste0(nombre, ".png")),
    p,
    width = width,
    height = height,
    dpi = 150,
    bg = "white"
  )
}

# TODO 0: crea la carpeta figuras/ si no existe.
dir.create("figuras", showWarnings = FALSE)

# TODO 1: carga data/ventas_express.csv en `ventas` e inspecciona la estructura
ventas <- read.csv("data/ventas_express.csv", stringsAsFactors = FALSE)
str(ventas)
print(colSums(is.na(ventas)))
print(head(ventas))

# TODO 2: tablas resumen por tienda y por tipo_dia
resumen_tienda <- ventas |>
  group_by(tienda) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(desc(mediana))

resumen_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(desc(mediana))

print(resumen_tienda)
print(resumen_tipo)

# TODO 3: ordena las tiendas por mediana descendente y conviértelas en factor.
orden_tienda <- resumen_tienda$tienda
ventas <- ventas |>
  mutate(
    tienda = factor(tienda, levels = orden_tienda),
    tipo_dia = factor(tipo_dia, levels = c("Laborable", "Fin de semana"))
  )

# TODO 4: gráfico de puntos por tienda
set.seed(7)
p_tienda <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.65, size = 2.1, color = AZUL) +
  stat_summary(
    fun = median, fun.min = median, fun.max = median,
    geom = "errorbar", width = 0.5, linewidth = 1.1, color = ORO
  ) +
  labs(
    title = "Ventas diarias por tienda — Piloto Express (30 días)",
    subtitle = "Línea dorada: mediana por tienda",
    x = "Tienda",
    y = "Ventas diarias (USD)"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p_tienda, "puntos_ventas_tienda")

# TODO 5: los mismos puntos, coloreados por tipo_dia
set.seed(7)
p_tipo <- ggplot(ventas, aes(x = tienda, y = ventas, color = tipo_dia)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.65, size = 2.1) +
  scale_color_manual(values = c("Laborable" = AZUL, "Fin de semana" = ORO)) +
  labs(
    title = "Ventas diarias por tienda y tipo de día",
    x = "Tienda",
    y = "Ventas diarias (USD)",
    color = "Tipo de día"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p_tipo, "puntos_ventas_tipo_dia")

# TODO 6: histogramas de 10 y 40 intervalos
limites <- range(ventas$ventas)
for (b in c(10, 40)) {
  p_hist <- ggplot(ventas, aes(x = ventas)) +
    geom_histogram(bins = b, boundary = limites[1], fill = AZUL, color = "white") +
    labs(
      title = paste0("Distribución de ventas diarias (", b, " intervalos)"),
      x = "Ventas diarias (USD)",
      y = "Días"
    ) +
    coord_cartesian(xlim = c(0, 4000)) +
    theme_minimal()
  guardar(p_hist, paste0("hist_bins", b))
}

# TODO 7: histograma elegido (20 intervalos) con media y mediana
media_global <- mean(ventas$ventas)
mediana_global <- median(ventas$ventas)

p_hist20 <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(bins = 20, boundary = limites[1], fill = AZUL, color = "white") +
  geom_vline(xintercept = media_global, color = ORO, linewidth = 1.1) +
  geom_vline(xintercept = mediana_global, color = "#1b1b1b", linewidth = 1.1, linetype = "dashed") +
  labs(
    title = "Distribución de ventas diarias (20 intervalos)",
    subtitle = sprintf("Línea sólida dorada: media (%.1f USD) · Discontinua: mediana (%.1f USD)", media_global, mediana_global),
    x = "Ventas diarias (USD)",
    y = "Días"
  ) +
  coord_cartesian(xlim = c(0, 4000)) +
  theme_minimal()
guardar(p_hist20, "hist_bins20")

# TODO 8: histograma por tipo de día (dos paneles)
medianas_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(mediana = median(ventas), .groups = "drop")

p_facet <- ggplot(ventas, aes(x = ventas, fill = tipo_dia)) +
  geom_histogram(bins = 20, boundary = limites[1], color = "white", show.legend = FALSE) +
  scale_fill_manual(values = c("Laborable" = AZUL, "Fin de semana" = ORO)) +
  geom_vline(
    data = medianas_tipo,
    aes(xintercept = mediana),
    inherit.aes = FALSE,
    linetype = "dashed",
    linewidth = 0.9,
    color = "#1b1b1b"
  ) +
  facet_wrap(~ tipo_dia, ncol = 2) +
  labs(
    title = "Ventas diarias por tipo de día (20 intervalos)",
    subtitle = "Línea discontinua: mediana de cada grupo",
    x = "Ventas diarias (USD)",
    y = "Días"
  ) +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)) +
  theme_minimal()
guardar(p_facet, "hist_por_tipo_dia", width = 9.2, height = 4)

# TODO 9: verificación final
for (b in c(10, 20, 40)) {
  h <- hist(ventas$ventas, breaks = seq(limites[1], limites[2], length.out = b + 1), plot = FALSE)
  cat(sprintf("\nConteos bins=%d:\n", b))
  print(h$counts)
}

cat("\n3 valores más bajos:\n")
print(head(ventas[order(ventas$ventas), c("fecha", "dia_semana", "tienda", "tipo_dia", "ventas")], 3))

cat("\n3 valores más altos:\n")
print(head(ventas[order(-ventas$ventas), c("fecha", "dia_semana", "tienda", "tipo_dia", "ventas")], 3))

archivos_png <- list.files("figuras", pattern = "\\.png$")
cat(sprintf("\nFiguras en figuras/: %d\n", length(archivos_png)))
print(archivos_png)
cat("Listo: revisa los gráficos en figuras/\n")
