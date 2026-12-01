"""Análisis de jugadores del fútbol colombiano.

Lee un CSV con columnas: jugador, equipo, posicion, edad, valor_mercado_millones_eur,
limpia los datos, calcula resúmenes por equipo y genera gráficos en la carpeta output/.

Uso:
    python src/analisis.py
    python src/analisis.py data/mi_archivo.csv
"""
import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO_POR_DEFECTO = RAIZ / "data" / "jugadores_ejemplo.csv"
SALIDA = RAIZ / "output"


def cargar_y_limpiar(ruta: Path) -> pd.DataFrame:
    df = pd.read_csv(ruta)
    df.columns = [c.strip().lower() for c in df.columns]
    df["edad"] = pd.to_numeric(df["edad"], errors="coerce")
    df["valor_mercado_millones_eur"] = pd.to_numeric(
        df["valor_mercado_millones_eur"], errors="coerce"
    )
    df = df.dropna(subset=["equipo", "edad", "valor_mercado_millones_eur"])
    df = df.drop_duplicates(subset=["jugador", "equipo"])
    return df


def resumen_por_equipo(df: pd.DataFrame) -> pd.DataFrame:
    resumen = (
        df.groupby("equipo")
        .agg(
            jugadores=("jugador", "count"),
            edad_promedio=("edad", "mean"),
            valor_total=("valor_mercado_millones_eur", "sum"),
            valor_promedio=("valor_mercado_millones_eur", "mean"),
        )
        .round(2)
        .sort_values("valor_total", ascending=False)
    )
    return resumen


def grafico_valor_por_equipo(resumen: pd.DataFrame) -> None:
    ax = resumen["valor_total"].sort_values().plot(kind="barh", figsize=(9, 5))
    ax.set_title("Valor de mercado total por equipo")
    ax.set_xlabel("Millones de euros")
    ax.set_ylabel("")
    plt.tight_layout()
    plt.savefig(SALIDA / "valor_por_equipo.png", dpi=150)
    plt.close()


def grafico_edad_vs_valor(df: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    plt.scatter(df["edad"], df["valor_mercado_millones_eur"], alpha=0.6)
    plt.title("Edad vs. valor de mercado")
    plt.xlabel("Edad")
    plt.ylabel("Valor de mercado (millones de euros)")
    plt.tight_layout()
    plt.savefig(SALIDA / "edad_vs_valor.png", dpi=150)
    plt.close()


def main() -> None:
    ruta = Path(sys.argv[1]) if len(sys.argv) > 1 else ARCHIVO_POR_DEFECTO
    SALIDA.mkdir(exist_ok=True)

    df = cargar_y_limpiar(ruta)
    resumen = resumen_por_equipo(df)

    print(f"Jugadores analizados: {len(df)}")
    print(resumen)

    resumen.to_csv(SALIDA / "resumen_por_equipo.csv")
    grafico_valor_por_equipo(resumen)
    grafico_edad_vs_valor(df)
    print(f"\nListo. Resultados guardados en: {SALIDA}")


if __name__ == "__main__":
    main()
