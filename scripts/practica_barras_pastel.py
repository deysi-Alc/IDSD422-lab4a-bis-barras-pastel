# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    #         Pista: pd.read_csv("data/ventas_diarias.csv")
    # ------------------------------------------------------------------
import pandas as pd

import numpy as np

import matplotlib.pyplot as plt
ventas = pd.read_csv("data/ventas_diarias.csv")

# carpeta para guardar los gráficos
import os
from matplotlib.ticker import FuncFormatter
os.makedirs("figuras", exist_ok=True)
    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    #         Pista: value_counts() y value_counts(normalize=True)
    #         Verifica que las absolutas suman 280 y las relativas 1.0.
    # ------------------------------------------------------------------
#Sacar frecuencia absolutas de regin y de sucursal

dias_region =ventas["region"].value_counts()
dias_suc = ventas["sucursal"].value_counts()
print(
    pd.DataFrame({
        "dias": dias_region,
        "sucursal": (dias_region /dias_region.sum()).round(3)

}))
print()
print("Dias por sucursal")
print()
print(dias_suc)

# frecuencia relativa de sucursal
print()
print("Proporcion de dias por sucursal")
print(pd.DataFrame({
    "dias": dias_suc,
    "prop": (dias_suc / dias_suc.sum()).round(3)
}))

# verificacion: absolutas suman 280 y relativas 1.0
print()
print("Suma absolutas region:", dias_region.sum(), "| sucursal:", dias_suc.sum())
print("Suma relativas region:", (dias_region / dias_region.sum()).sum(), "| sucursal:", (dias_suc / dias_suc.sum()).sum())
    # ------------------------------------------------------------------
    # TODO 3: barras de días por región
    #         - `plot(kind="bar")`
    #         - título, xlabel "Región", ylabel "Días registrados"
    #         - escala desde cero (set_ylim(0, 200))
    #         - guardar con guardar(fig, "barras_dias_region")
    # ------------------------------------------------------------------
fig, ax= plt.subplots(figsize=(6,3.8))
dias_region.plot(kind="bar", color="#234935",edgecolor= "black",ax=ax)
ax.set_title("Dias de venta por region")
ax.set_xlabel("Region")
ax.set_ylabel("Dias registrados")
ax.set_ylim(0,200)
ax.tick_params(axis="x", rotation= 0)

#guardo el grafico
fig.tight_layout()
fig.savefig("ventas_dias.png", dpi=150, bbox_inches="tight",facecolor="white")
#plt.close(fig)

# copia en figuras/
fig.savefig("figuras/barras_dias_region.png", dpi=150, bbox_inches="tight", facecolor="white")
    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal
    #         - horizontales: `plot(kind="barh")`
    #         - xlabel "Días registrados", xlim 0–60
    #         - guardar con guardar(fig, "barras_dias_sucursal")
    # ------------------------------------------------------------------
# Barras por sucursal , horizontales porque los nombres son largos

fig, ax= plt.subplots(figsize=(6,3.8))

dias_suc.plot(kind="barh", color="#234935",edgecolor= "black",ax=ax)
ax.set_title("Dias de venta por sucursal")
ax.set_xlabel("Dias registrados")
ax.set_ylabel("")
ax.set_xlim(0,60)

# hacer 3 y 4

#guardo el grafico
fig.tight_layout()
fig.savefig("figuras/barras_dias_sucursal.png", dpi=150, bbox_inches="tight", facecolor="white")
    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal
    #         Pista: ventas.groupby("region")["ventas"].sum()
    #                ventas.groupby("sucursal")["ventas"].sum()
    #         Calcula también la venta media por día (volumen / días).
    # ------------------------------------------------------------------
# Volumen de ventas (USD) por region y por sucursal

vol_region = ventas.groupby("region")["ventas"].sum()
vol_suc = ventas.groupby("sucursal")["ventas"].sum()

print("Volumen por region")
print(vol_region)
print()
print("Volumen por sucursal")
print(vol_suc)

# Venta media por dia = volumen / dias

media_region = (vol_region / dias_region).round(2)
media_suc = (vol_suc / dias_suc).round(2)

print()
print(pd.DataFrame({
    "dias": dias_region,
    "ventas": vol_region,
    "media_dia": media_region
}))
print()
print(pd.DataFrame({
    "dias": dias_suc,
    "ventas": vol_suc,
    "media_dia": media_suc
}))
    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    #         - por región: barras verticales, eje Y "Ventas (USD)",
    #           escala desde cero y separador de miles.
    #         - por sucursal: barras horizontales y ordenadas por magnitud,
    #           eje X "Ventas (USD)".
    #         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
    # ------------------------------------------------------------------
# Barras de volumen por region

vol_region_o = vol_region.sort_values(ascending=False)

fig, ax= plt.subplots(figsize=(6,3.8))
vol_region_o.plot(kind="bar", color="#234935",edgecolor= "black",ax=ax)
ax.set_title("Volumen de ventas por region")
ax.set_xlabel("Region")
ax.set_ylabel("Ventas (USD)")
ax.set_ylim(0, vol_region_o.max()*1.15)
ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
ax.tick_params(axis="x", rotation= 0)

#guardo el grafico
fig.tight_layout()
fig.savefig("figuras/barras_volumen_region.png", dpi=150, bbox_inches="tight", facecolor="white")

# Barras de volumen por sucursal , horizontales y ordenadas por magnitud

vol_suc_o = vol_suc.sort_values(ascending=True)

fig, ax= plt.subplots(figsize=(6,3.8))

vol_suc_o.plot(kind="barh", color="#234935",edgecolor= "black",ax=ax)
ax.set_title("Volumen de ventas por sucursal")
ax.set_xlabel("Ventas (USD)")
ax.set_ylabel("")
ax.set_xlim(0, vol_suc_o.max()*1.15)
ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))

#guardo el grafico
fig.tight_layout()
fig.savefig("figuras/barras_volumen_sucursal.png", dpi=150, bbox_inches="tight", facecolor="white")
    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías)
    #         - `plot(kind="pie", autopct="%.1f%%", startangle=90)`
    #         - sin ylabel; título "Proporción de días por región"
    #         - guardar "pastel_dias_region"
    #         - En el informe: ¿aporta algo frente a las barras?
    # ------------------------------------------------------------------
# Pastel

fix,ax = plt.subplots(figsize=(5,4))
dias_region.plot(kind="pie",autopct="%1.1f%%",startangle=90,
                 counterclock=False, colors=["#0000FF","#00FF00"], ax=ax)
ax.set_title("Proporción de días por región")
ax.set_ylabel("")

#guardo el grafico
fix.tight_layout()
fix.savefig("figuras/pastel_dias_region.png", dpi=150, bbox_inches="tight", facecolor="white")

# En el informe: ¿aporta algo frente a las barras?
    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías)
    #         - mismo esquema, con la participación por volumen
    #         - guardar "pastel_volumen_sucursal"
    #         - En el informe: ¿se distingue la porción mayor de la segunda?
    # ------------------------------------------------------------------
# Pastel de sucursal por volumen de ventas

fig,ax = plt.subplots(figsize=(5,4))
vol_suc.sort_values(ascending=False).plot(kind="pie",autopct="%1.1f%%",startangle=90,
                 counterclock=False, colors=["#0000FF","#00FF00","#FF0000","#FFA500","#800080"], ax=ax)
ax.set_title("Participacion en el volumen de ventas por sucursal")
ax.set_ylabel("")

#guardo el grafico
fig.tight_layout()
fig.savefig("figuras/pastel_volumen_sucursal.png", dpi=150, bbox_inches="tight", facecolor="white")

# En el informe: ¿se distingue la porción mayor de la segunda?
    # ------------------------------------------------------------------
    # TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
    #         Pista: print(pd.DataFrame({...})) y un print final.
    # ------------------------------------------------------------------
# Tablas de referencia

print("Dias por region")
print(pd.DataFrame({"dias": dias_region, "prop": (dias_region / dias_region.sum()).round(3)}))
print()
print("Dias por sucursal")
print(pd.DataFrame({"dias": dias_suc, "prop": (dias_suc / dias_suc.sum()).round(3)}))
print()
print("Volumen y venta media por region")
print(pd.DataFrame({"ventas": vol_region, "media_dia": media_region}))
print()
print("Volumen y venta media por sucursal")
print(pd.DataFrame({"ventas": vol_suc, "media_dia": media_suc}))

# Confirmo los 6 graficos

esperados = ["barras_dias_region","barras_dias_sucursal","barras_volumen_region",
             "barras_volumen_sucursal","pastel_dias_region","pastel_volumen_sucursal"]
print()
for nombre in esperados:
    print(nombre, "->", os.path.exists(f"figuras/{nombre}.png"))

print("Listo: revisa los gráficos en figuras/")
    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
