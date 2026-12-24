# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # TODO 1: carga y verificación
    ventas = pd.read_csv("data/ventas_express.csv")
    print("=== Forma y tipos ===")
    print(ventas.shape)
    print(ventas.dtypes)
    print("=== Faltantes ===")
    print(ventas.isna().sum())
    print("=== Primeras filas ===")
    print(ventas.head())

    # TODO 2: tablas resumen
    resumen_tienda = (
        ventas.groupby("tienda")["ventas"]
        .agg(count="count", mean="mean", median="median", std="std", min="min", max="max")
        .sort_values("median", ascending=False)
    )
    resumen_tipo = (
        ventas.groupby("tipo_dia")["ventas"]
        .agg(count="count", mean="mean", median="median", std="std", min="min", max="max")
        .sort_values("median", ascending=False)
    )
    print("\n=== Resumen por tienda ===")
    print(resumen_tienda.round(2))
    print("\n=== Resumen por tipo_dia ===")
    print(resumen_tipo.round(2))
    print("\n=== Conteos de verificación ===")
    print("Total:", len(ventas), "| Por tienda:", ventas.groupby("tienda").size().to_dict())
    print("Por tipo_dia:", ventas["tipo_dia"].value_counts().to_dict())

    # TODO 3: gráfico de puntos por tienda (ordenado por mediana descendente)
    orden = resumen_tienda.index.tolist()
    posicion = {tienda: i for i, tienda in enumerate(orden)}
    x = ventas["tienda"].map(posicion).to_numpy(dtype=float)

    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=32,
        color=AZUL,
        alpha=0.65,
        edgecolors="white",
        linewidths=0.4,
    )
    medianas_tienda = ventas.groupby("tienda")["ventas"].median().reindex(orden).to_numpy()
    ax.hlines(
        y=medianas_tienda,
        xmin=np.arange(len(orden)) - 0.25,
        xmax=np.arange(len(orden)) + 0.25,
        colors=ORO,
        linewidth=2.4,
    )
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda — Piloto Express (30 días)")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    leyenda_med = [Line2D([0], [0], color=ORO, lw=2.4, label="Mediana por tienda")]
    ax.legend(handles=leyenda_med, loc="upper right")
    guardar(fig, "puntos_ventas_tienda")

    # TODO 4: mismos puntos coloreados por tipo_dia (mismo orden y mismo jitter)
    colores = ventas["tipo_dia"].map({"Laborable": AZUL, "Fin de semana": ORO})
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=32,
        c=colores,
        alpha=0.65,
        edgecolors="white",
        linewidths=0.4,
    )
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda y tipo de día")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    handles_tipo = [
        Line2D([0], [0], marker="o", color="w", label="Laborable", markerfacecolor=AZUL, markersize=7),
        Line2D([0], [0], marker="o", color="w", label="Fin de semana", markerfacecolor=ORO, markersize=7),
    ]
    ax.legend(handles=handles_tipo, title="Tipo de día", loc="upper right")
    guardar(fig, "puntos_ventas_tipo_dia")

    # TODO 5: histogramas de 10 y 40 intervalos con mismos límites
    valores = ventas["ventas"]
    limites = (valores.min(), valores.max())
    for bins in (10, 40):
        fig, ax = plt.subplots(figsize=(7, 4.2))
        ax.hist(valores, bins=bins, range=limites, color=AZUL, edgecolor="white")
        ax.set_title(f"Distribución de ventas diarias ({bins} intervalos)")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_ylabel("Días")
        ax.set_xlim(0, 4000)
        guardar(fig, f"hist_bins{bins}")

    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    media = valores.mean()
    mediana = valores.median()
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.hist(valores, bins=20, range=limites, color=AZUL, edgecolor="white")
    ax.axvline(media, color=ORO, linewidth=2.0, linestyle="-", label=f"Media: {media:,.1f} USD")
    ax.axvline(mediana, color="#1b1b1b", linewidth=2.0, linestyle="--", label=f"Mediana: {mediana:,.1f} USD")
    ax.set_title("Distribución de ventas diarias (20 intervalos)")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días")
    ax.set_xlim(0, 4000)
    ax.legend(loc="upper right")
    guardar(fig, "hist_bins20")

    # TODO 7: histograma por tipo de día (dos paneles, mismos bins y escala)
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4), sharex=True, sharey=True)
    for ax, grupo, color in zip(axes, ["Laborable", "Fin de semana"], [AZUL, ORO]):
        datos = ventas.loc[ventas["tipo_dia"] == grupo, "ventas"]
        med_grupo = datos.median()
        ax.hist(datos, bins=20, range=limites, color=color, edgecolor="white")
        ax.axvline(med_grupo, color="#1b1b1b", linewidth=1.6, linestyle="--", label=f"Mediana: {med_grupo:,.1f}")
        ax.set_title(f"{grupo} (n = {len(datos)})")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.legend(loc="upper right")
    axes[0].set_ylabel("Días")
    axes[0].set_xlim(0, 4000)
    axes[0].set_ylim(0, 30)
    fig.suptitle("Ventas diarias por tipo de día (20 intervalos)", fontsize=12)
    guardar(fig, "hist_por_tipo_dia")

    # TODO 8: verificación final
    for b in (10, 20, 40):
        counts, edges = np.histogram(valores, bins=b, range=limites)
        print(f"\nConteos bins={b}: {counts.tolist()}")
        print(f"Bordes bins={b}: {[round(float(e), 1) for e in edges]}")

    print("\n3 valores más bajos:")
    print(ventas.nsmallest(3, "ventas")[["fecha", "dia_semana", "tienda", "tipo_dia", "ventas"]])
    print("\n3 valores más altos:")
    print(ventas.nlargest(3, "ventas")[["fecha", "dia_semana", "tienda", "tipo_dia", "ventas"]])

    pngs = sorted(p.name for p in SALIDA.glob("*.png"))
    print(f"\nFiguras generadas ({len(pngs)}): {pngs}")
    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
