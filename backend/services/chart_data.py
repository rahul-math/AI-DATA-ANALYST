import pandas as pd


def generate_chart_data(df: pd.DataFrame):
    charts = []

    numeric = df.select_dtypes(include="number")
    categorical = df.select_dtypes(include="object")

    # Histograms
    for col in numeric.columns:
        charts.append({
            "type": "histogram",
            "title": f"{col} Distribution",
            "x": df[col].dropna().tolist(),
        })

    # Bar charts
    for col in categorical.columns:
        if df[col].nunique() <= 15:
            counts = df[col].value_counts()

            charts.append({
                "type": "bar",
                "title": col,
                "x": counts.index.tolist(),
                "y": counts.values.tolist(),
            })

    # Scatter
    if len(numeric.columns) >= 2:

        charts.append({
            "type": "scatter",
            "title": "Scatter Plot",
            "x": df[numeric.columns[0]].tolist(),
            "y": df[numeric.columns[1]].tolist(),
        })

    return charts