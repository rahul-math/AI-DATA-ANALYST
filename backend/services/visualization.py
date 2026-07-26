from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

CHART_DIR = Path("charts")
CHART_DIR.mkdir(exist_ok=True)


def save_chart():
    """Save current matplotlib figure and return only the filename."""
    plt.tight_layout()
    plt.savefig(CHART_DIR / current_filename)
    plt.close()
    return current_filename


def generate_visualizations(df: pd.DataFrame):

    generated = []

    numeric = df.select_dtypes(include="number")

    categorical = df.select_dtypes(include="object")

    # ---------------- Histogram ----------------

    for col in numeric.columns:

        plt.figure(figsize=(6, 4))

        df[col].dropna().hist(color="steelblue", edgecolor="black")

        plt.title(f"{col} Distribution")

        global current_filename
        current_filename = f"{col}_histogram.png"

        generated.append(save_chart())

    # ---------------- Box Plot ----------------

    for col in numeric.columns:

        plt.figure(figsize=(6, 4))

        plt.boxplot(df[col].dropna())

        plt.title(f"{col} Boxplot")

        current_filename = f"{col}_boxplot.png"

        generated.append(save_chart())

    # ---------------- Bar Chart ----------------

    for col in categorical.columns:

        if df[col].nunique() <= 15:

            plt.figure(figsize=(8, 5))

            df[col].value_counts().plot(kind="bar")

            plt.title(col)

            current_filename = f"{col}_bar.png"

            generated.append(save_chart())

    # ---------------- Pie Chart ----------------

    for col in categorical.columns:

        if df[col].nunique() <= 8:

            plt.figure(figsize=(6, 6))

            df[col].value_counts().plot(kind="pie", autopct="%1.1f%%")

            plt.ylabel("")

            plt.title(col)

            current_filename = f"{col}_pie.png"

            generated.append(save_chart())

    # ---------------- Scatter Plot ----------------

    if len(numeric.columns) >= 2:

        x = numeric.columns[0]

        y = numeric.columns[1]

        plt.figure(figsize=(6, 4))

        plt.scatter(df[x], df[y])

        plt.xlabel(x)

        plt.ylabel(y)

        plt.title("Scatter Plot")

        current_filename = "scatter.png"

        generated.append(save_chart())

    # ---------------- Heatmap ----------------

    if len(numeric.columns) >= 2:

        corr = numeric.corr()

        plt.figure(figsize=(8, 6))

        plt.imshow(corr, cmap="coolwarm")

        plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)

        plt.yticks(range(len(corr.columns)), corr.columns)

        plt.colorbar()

        plt.title("Correlation Heatmap")

        current_filename = "heatmap.png"

        generated.append(save_chart())

    return generated

def generate_ai_visualization(df: pd.DataFrame, instruction: dict):

    chart = instruction.get("chart", "").lower()

    x = instruction.get("x")

    y = instruction.get("y")

    global current_filename

    # ---------------- Histogram ----------------

    if chart == "histogram":

        plt.figure(figsize=(6,4))

        df[x].dropna().hist(
            color="steelblue",
            edgecolor="black"
        )

        plt.title(f"{x} Distribution")

        current_filename = f"{x}_histogram.png"

        return save_chart()

    # ---------------- Box Plot ----------------

    elif chart == "box":

        plt.figure(figsize=(6,4))

        plt.boxplot(df[y].dropna())

        plt.title(f"{y} Box Plot")

        current_filename = f"{y}_box.png"

        return save_chart()

    # ---------------- Scatter ----------------

    elif chart == "scatter":

        plt.figure(figsize=(6,4))

        plt.scatter(df[x], df[y])

        plt.xlabel(x)

        plt.ylabel(y)

        plt.title(f"{x} vs {y}")

        current_filename = f"{x}_{y}_scatter.png"

        return save_chart()

    # ---------------- Line ----------------

    elif chart == "line":

        plt.figure(figsize=(6,4))

        plt.plot(df[x], df[y])

        plt.xlabel(x)

        plt.ylabel(y)

        plt.title(f"{x} vs {y}")

        current_filename = f"{x}_{y}_line.png"

        return save_chart()

    # ---------------- Bar ----------------

    elif chart == "bar":

        plt.figure(figsize=(8,5))

        df[x].value_counts().plot(kind="bar")

        plt.title(x)

        current_filename = f"{x}_bar.png"

        return save_chart()

    # ---------------- Pie ----------------

    elif chart == "pie":

        plt.figure(figsize=(6,6))

        df[x].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%"
        )

        plt.ylabel("")

        plt.title(x)

        current_filename = f"{x}_pie.png"

        return save_chart()

    # ---------------- Heatmap ----------------

    elif chart == "heatmap":

        numeric = df.select_dtypes(include="number")

        corr = numeric.corr()

        plt.figure(figsize=(8,6))

        plt.imshow(corr, cmap="coolwarm")

        plt.xticks(
            range(len(corr.columns)),
            corr.columns,
            rotation=90
        )

        plt.yticks(
            range(len(corr.columns)),
            corr.columns
        )

        plt.colorbar()

        plt.title("Correlation Heatmap")

        current_filename = "heatmap.png"

        return save_chart()

    else:

        raise ValueError("Unsupported chart type")