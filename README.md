# Análisis de jugadores del fútbol colombiano 2026 ⚽

## Descripción

Proyecto de análisis de datos sobre jugadores de ocho clubes del fútbol profesional colombiano durante 2026. Se estudian variables como edad, posición, nacionalidad y valor de mercado para identificar patrones y comparar la composición de las plantillas.

## Objetivo

Analizar la composición de las plantillas y la distribución del valor de mercado entre los clubes seleccionados, identificando diferencias de edad, nacionalidad y valoración económica.

## Datos analizados

- 215 jugadores.
- 8 clubes.
- 11 nacionalidades.
- Variables: jugador, posición, club, edad, nacionalidad y valor de mercado en euros.

## Herramientas utilizadas

- Python 3.14
- Pandas: limpieza, transformación y análisis de datos.
- Matplotlib: visualización de resultados.
- Git y GitHub: control de versiones y publicación del proyecto.

## Principales análisis

1. Número de jugadores por equipo.
2. Edad promedio de las plantillas.
3. Valor de mercado total y promedio por club.
4. Cantidad de jugadores con valor de mercado disponible.
5. Distribución de nacionalidades por equipo.
6. Relación entre edad y valor de mercado.

## Resultados destacados

- Atlético Nacional registra el mayor valor de mercado agregado, con €24,38 millones.
- América de Cali ocupa el segundo lugar, con €16,95 millones.
- Colombia es la nacionalidad predominante en los ocho clubes analizados.

## Visualizaciones

Los gráficos generados se encuentran en la carpeta `output/`:

- `valor_por_equipo.png`: comparación del valor de mercado por club.
- `edad_vs_valor.png`: relación entre edad y valor de mercado.

## Estructura del proyecto

```text
analisis-futbol-colombiano/
│
├── Data/
│   └── jugadores_2026.csv
│
├── Notebook/
│
├── SRC/
│   └── analisis.py
│
├── output/
│   ├── resumen_por_equipo.csv
│   ├── nacionalidades_por_equipo.csv
│   ├── valor_por_equipo.png
│   └── edad_vs_valor.png
│
├── README.md
└── requirements.txt
```

## Ejecución

Instalar las dependencias:

```bash
py -m pip install -r requirements.txt
```

Ejecutar el análisis desde la carpeta principal:

```bash
py SRC/analisis.py
```

## Autor

Pablo Cabrera
