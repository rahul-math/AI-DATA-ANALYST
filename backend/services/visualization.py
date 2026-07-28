from pathlib import Path
import pandas as pd

CHART_DIR = Path("charts")
CHART_DIR.mkdir(exist_ok=True)


def get_plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


def save_chart(plt, filename):
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=150, bbox_inches="tight")
    plt.close()
    return filename


def generate_visualizations(df: pd.DataFrame):

    plt = get_plt()

    generated = []

    numeric = df.select_dtypes(include="number")
    categorical = df.select_dtypes(include=["object", "category"])

    # ---------------- Histogram ----------------

    for col in numeric.columns:

        plt.figure(figsize=(6, 4))

        df[col].dropna().hist(
            color="steelblue",
            edgecolor="black"
        )

        plt.title(f"{col} Distribution")

        generated.append(
            save_chart(
                plt,
                f"{col}_histogram.png"
            )
        )

    # ---------------- Box Plot ----------------

    for col in numeric.columns:

        plt.figure(figsize=(6, 4))

        plt.boxplot(df[col].dropna())

        plt.title(f"{col} Box Plot")

        generated.append(
            save_chart(
                plt,
                f"{col}_boxplot.png"
            )
        )

    # ---------------- Bar Chart ----------------

    for col in categorical.columns:

        if df[col].nunique() <= 15:

            plt.figure(figsize=(8, 5))

            df[col].value_counts().plot(kind="bar")

            plt.title(col)

            generated.append(
                save_chart(
                    plt,
                    f"{col}_bar.png"
                )
            )

    # ---------------- Pie Chart ----------------

    for col in categorical.columns:

        if df[col].nunique() <= 8:

            plt.figure(figsize=(6, 6))

            df[col].value_counts().plot(
                kind="pie",
                autopct="%1.1f%%"
            )

            plt.ylabel("")
            plt.title(col)

            generated.append(
                save_chart(
                    plt,
                    f"{col}_pie.png"
                )
            )

    # ---------------- Scatter ----------------

    if len(numeric.columns) >= 2:

        x = numeric.columns[0]
        y = numeric.columns[1]

        plt.figure(figsize=(6, 4))

        plt.scatter(df[x], df[y])

        plt.xlabel(x)
        plt.ylabel(y)

        plt.title(f"{x} vs {y}")

        generated.append(
            save_chart(
                plt,
                "scatter.png"
            )
        )

    # ---------------- Heatmap ----------------

    if len(numeric.columns) >= 2:

        corr = numeric.corr()

        plt.figure(figsize=(8, 6))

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

        generated.append(
            save_chart(
                plt,
                "heatmap.png"
            )
        )

    return generated


def generate_ai_visualization(df: pd.DataFrame, instruction: dict):

    plt = get_plt()

    chart = instruction.get("chart", "").lower()
    x = instruction.get("x")
    y = instruction.get("y")

    if chart == "histogram":

        plt.figure(figsize=(6, 4))

        df[x].dropna().hist(
            color="steelblue",
            edgecolor="black"
        )

        plt.title(f"{x} Distribution")

        return save_chart(
            plt,
            f"{x}_histogram.png"
        )

    elif chart == "box":

        plt.figure(figsize=(6, 4))

        plt.boxplot(df[y].dropna())

        plt.title(f"{y} Box Plot")

        return save_chart(
            plt,
            f"{y}_box.png"
        )

    elif chart == "scatter":

        plt.figure(figsize=(6, 4))

        plt.scatter(df[x], df[y])

        plt.xlabel(x)
        plt.ylabel(y)

        plt.title(f"{x} vs {y}")

        return save_chart(
            plt,
            f"{x}_{y}_scatter.png"
        )

    elif chart == "line":

        plt.figure(figsize=(6, 4))

        plt.plot(df[x], df[y])

        plt.xlabel(x)
        plt.ylabel(y)

        plt.title(f"{x} vs {y}")

        return save_chart(
            plt,
            f"{x}_{y}_line.png"
        )

    elif chart == "bar":

        plt.figure(figsize=(8, 5))

        df[x].value_counts().plot(kind="bar")

        plt.title(x)

        return save_chart(
            plt,
            f"{x}_bar.png"
        )

    elif chart == "pie":

        plt.figure(figsize=(6, 6))

        df[x].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%"
        )

        plt.ylabel("")
        plt.title(x)

        return save_chart(
            plt,
            f"{x}_pie.png"
        )

    elif chart == "heatmap":

        numeric = df.select_dtypes(include="number")

        corr = numeric.corr()

        plt.figure(figsize=(8, 6))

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

        return save_chart(
            plt,
            "heatmap.png"
        )

    else:
        raise ValueError("Unsupported chart type")