import os
import uuid
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


CHART_FOLDER = "charts"
os.makedirs(CHART_FOLDER, exist_ok=True)


def generate_ai_chart(df: pd.DataFrame, instruction: dict):

    chart = instruction.get("chart", "").lower()

    filename = f"{uuid.uuid4().hex}.png"

    filepath = os.path.join(CHART_FOLDER, filename)

    plt.figure(figsize=(10, 6))

    # ----------------------------
    # Histogram
    # ----------------------------

    if chart == "histogram":

        x = instruction["x"]

        sns.histplot(df[x], kde=True)

        plt.title(f"{x} Distribution")

    # ----------------------------
    # Scatter
    # ----------------------------

    elif chart == "scatter":

        sns.scatterplot(
            data=df,
            x=instruction["x"],
            y=instruction["y"]
        )

        plt.title(
            f"{instruction['x']} vs {instruction['y']}"
        )

    # ----------------------------
    # Line
    # ----------------------------

    elif chart == "line":

        sns.lineplot(
            data=df,
            x=instruction["x"],
            y=instruction["y"]
        )

    # ----------------------------
    # Bar
    # ----------------------------

    elif chart == "bar":

        counts = df[instruction["x"]].value_counts()

        sns.barplot(
            x=counts.index,
            y=counts.values
        )

        plt.xticks(rotation=45)

    # ----------------------------
    # Pie
    # ----------------------------

    elif chart == "pie":

        counts = df[instruction["x"]].value_counts()

        plt.pie(
            counts.values,
            labels=counts.index,
            autopct="%1.1f%%"
        )

    # ----------------------------
    # Box
    # ----------------------------

    elif chart == "box":

        sns.boxplot(
            data=df,
            x=instruction["x"],
            y=instruction["y"]
        )

    # ----------------------------
    # Heatmap
    # ----------------------------

    elif chart == "heatmap":

        corr = df.select_dtypes("number").corr()

        sns.heatmap(
            corr,
            annot=True,
            cmap="coolwarm"
        )

    else:

        raise Exception("Unsupported chart")

    plt.tight_layout()

    plt.savefig(filepath)

    plt.close()

    return filename