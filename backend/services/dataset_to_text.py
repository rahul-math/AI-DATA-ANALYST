import pandas as pd


def dataframe_to_text(df: pd.DataFrame):

    rows = []

    for _, row in df.iterrows():

        rows.append(
            ", ".join(
                f"{column}: {value}"
                for column, value in row.items()
            )
        )

    return rows