# practica_barras_pastel.R — Práctica guiada 4a-bis (R)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_barras_pastel.R
#
# Requiere: ggplot2, dplyr, scales.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

library(ggplot2)
library(dplyr)
library(scales)

AZUL <- "#205080"; ORO <- "#8a6d1f"
dir.create("figuras", showWarnings = FALSE)


guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")),
         p, width = width, height = height, dpi = 150, bg = "white")
}


# ---------------------------------------------------------------------------
# TODO 1: carga data/ventas_diarias.csv en `ventas`
#         Pista: read.csv("data/ventas_diarias.csv")
# ---------------------------------------------------------------------------

library(ggplot2)
library(dplyr)

ventas <- read.csv("data/ventas_diarias.csv")
library(scales)

AZUL <- "#205080"; ORO <- "#8a6d1f"
dir.create("figuras", showWarnings = FALSE)

guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")),
         p, width = width, height = height, dpi = 150, bg = "white")
}
# ---------------------------------------------------------------------------
# TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
#         Pista: count(region) |> mutate(prop = n / sum(n))
#         Verifica que las absolutas suman 280 y las relativas 1.0.
# ---------------------------------------------------------------------------
#Frecuencias

dias_region <- ventas |> count(region)
dias_suc <- ventas |> count(sucursal)

print(dias_region |> mutate(prop=(n/sum(n))))
print(dias_suc)

# frecuencia relativa de sucursal
print(dias_suc |> mutate(prop=(n/sum(n))))

# verificacion: absolutas suman 280 y relativas 1.0
cat("Suma absolutas region:", sum(dias_region$n), "| sucursal:", sum(dias_suc$n), "\n")
cat("Suma relativas region:", sum(dias_region$n / sum(dias_region$n)), "| sucursal:", sum(dias_suc$n / sum(dias_suc$n)), "\n")
# ---------------------------------------------------------------------------
# TODO 3: barras de días por región
#         - geom_col() con reorder(region, -n)
#         - labs(title, x = "Región", y = "Días registrados")
#         - escala desde cero: scale_y_continuous(limits = c(0, 200))
#         - guardar con guardar(p, "barras_dias_region")
# ---------------------------------------------------------------------------
ggplot(dias_region , aes(x=reorder(region, -n), y=n)) +
     geom_col(fill='#CD5C5C', color ="black") +
     labs(title = "DIAS DE VENTA POR REGION", x = "Region", y = "Dias registrados")+
     scale_y_continuous(limits= c (0,200))+
     theme_minimal()

guardar(last_plot(), "barras_dias_region")
# ---------------------------------------------------------------------------
# TODO 4: barras de días por sucursal
#         - horizontales: aes(x = n, y = reorder(sucursal, n)) + geom_col()
#         - x = "Días registrados", y = NULL
#         - scale_x_continuous(limits = c(0, 60))
#         - guardar "barras_dias_sucursal"
# ---------------------------------------------------------------------------
ggplot(dias_suc , aes(y=reorder(sucursal, -n), x=n)) +
     geom_col(fill='#CD5C5C', color ="black") +
     labs(title = "DIAS DE VENTA POR SUCURSAL", x = "Dias registrados", y = "Sucursal")+
     scale_x_continuous(limits= c (0,60))+
     theme_minimal()

guardar(last_plot(), "barras_dias_sucursal")
# ---------------------------------------------------------------------------
# TODO 5: volumen por región y por sucursal
#         Pista: group_by(region) |> summarise(ventas = sum(ventas))
#                group_by(sucursal) |> summarise(ventas = sum(ventas))
#         Calcula también la venta media por día (volumen / días).
# ---------------------------------------------------------------------------
# Volumen de ventas (USD) por region y por sucursal

vol_region <- ventas |> group_by(region) |> summarise(ventas = sum(ventas))
vol_suc <- ventas |> group_by(sucursal) |> summarise(ventas = sum(ventas))

print(vol_region)
print(vol_suc)

# Venta media por dia = volumen / dias

media_region <- vol_region |> left_join(dias_region, by="region") |> mutate(media_dia = round(ventas / n, 2))
media_suc <- vol_suc |> left_join(dias_suc, by="sucursal") |> mutate(media_dia = round(ventas / n, 2))

print(media_region)
print(media_suc)
# ---------------------------------------------------------------------------
# TODO 6: barras de volumen
#         - por región: geom_col(), eje Y "Ventas (USD)",
#           escala desde cero y labels = label_comma().
#         - por sucursal: horizontales y ordenadas por magnitud,
#           eje X "Ventas (USD)".
#         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
# ---------------------------------------------------------------------------
# Barras de volumen por region

ggplot(vol_region , aes(x=reorder(region, -ventas), y=ventas)) +
     geom_col(fill='#CD5C5C', color ="black") +
     labs(title = "VOLUMEN DE VENTAS POR REGION", x = "Region", y = "Ventas (USD)")+
     scale_y_continuous(limits= c (0, max(vol_region$ventas)*1.15), labels = label_comma())+
     theme_minimal()

guardar(last_plot(), "barras_volumen_region")

# Barras de volumen por sucursal , horizontales y ordenadas por magnitud

ggplot(vol_suc , aes(y=reorder(sucursal, ventas), x=ventas)) +
     geom_col(fill='#CD5C5C', color ="black") +
     labs(title = "VOLUMEN DE VENTAS POR SUCURSAL", x = "Ventas (USD)", y = "Sucursal")+
     scale_x_continuous(limits= c (0, max(vol_suc$ventas)*1.15), labels = label_comma())+
     theme_minimal()

guardar(last_plot(), "barras_volumen_sucursal")
# ---------------------------------------------------------------------------
# TODO 7: pastel de región (2 categorías)
#         - geom_col(width = 1) + coord_polar("y") + theme_void()
#         - etiquetas con percent(prop, accuracy = 0.1) y geom_text()
#         - guardar "pastel_dias_region"
#         - En el informe: ¿aporta algo frente a las barras?
# ---------------------------------------------------------------------------
dias_region_pie <- dias_region |> mutate(prop=(n/sum(n)))
ggplot(dias_region_pie, aes(x="", y=n, fill=region)) +
  geom_col(width=1 , color="white") +
  coord_polar("y", start=0)+
  labs(title="proprcion de dias por region")+
  scale_fill_manual(values=c(Costa="#0F0FD0", Sierra="#F08080"))+
  theme_void()

# Pastel con etiquetas de porcentaje
pastel_region <- last_plot() +
  geom_text(aes(label=percent(prop, accuracy=0.1)), position=position_stack(vjust=0.5))
print(pastel_region)

guardar(pastel_region, "pastel_dias_region")

# En el informe: ¿aporta algo frente a las barras?
# ---------------------------------------------------------------------------
# TODO 8: pastel de sucursal (5 categorías)
#         - mismo esquema, con la participación por volumen
#         - guardar "pastel_volumen_sucursal"
#         - En el informe: ¿se distingue la porción mayor de la segunda?
# ---------------------------------------------------------------------------
# Pastel de sucursal por volumen de ventas

vol_suc_pie <- vol_suc |> mutate(prop=(ventas/sum(ventas)))
pastel_suc <- ggplot(vol_suc_pie, aes(x="", y=ventas, fill=sucursal)) +
  geom_col(width=1 , color="white") +
  coord_polar("y", start=0)+
  geom_text(aes(label=percent(prop, accuracy=0.1)), position=position_stack(vjust=0.5))+
  labs(title="participacion en el volumen de ventas por sucursal")+
  scale_fill_manual(values=c("Quito Norte"="#0F0FD0", "Quito Sur"="#F08080", "Guayaquil Centro"="#2E8B57", "Guayaquil Norte"="#FFA500", "Cuenca"="#800080"))+
  theme_void()
print(pastel_suc)

guardar(pastel_suc, "pastel_volumen_sucursal")

# En el informe: ¿se distingue la porción mayor de la segunda?
# ---------------------------------------------------------------------------
# TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
#         Pista: print(...) y cat("Listo: revisa los gráficos en figuras/\n")
# ---------------------------------------------------------------------------
# Tablas de referencia

print(dias_region |> mutate(prop=(n/sum(n))))
print(dias_suc |> mutate(prop=(n/sum(n))))
print(media_region)
print(media_suc)

# Confirmo los 6 graficos

esperados <- c("barras_dias_region","barras_dias_sucursal","barras_volumen_region",
               "barras_volumen_sucursal","pastel_dias_region","pastel_volumen_sucursal")
for (nombre in esperados) {
  cat(nombre, "->", file.exists(file.path("figuras", paste0(nombre, ".png"))), "\n")
}

cat("Listo: revisa los gráficos en figuras/\n")
