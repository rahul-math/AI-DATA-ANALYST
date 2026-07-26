import pandas as pd
from pathlib import Path


def clean_dataset(df: pd.DataFrame, output_path: str):
    """
    Clean dataset and save cleaned version.
    """

    original_rows = len(df)

    # Remove fully empty rows
    df = df.dropna(how="all")

    # Remove fully empty columns
    df = df.dropna(axis=1, how="all")

    # Count duplicate rows
    duplicate_count = int(df.duplicated().sum())

    # Remove duplicates
    df = df.drop_duplicates()

    missing_before = int(df.isna().sum().sum())

    # Fill missing values
    for column in df.columns:

        if pd.api.types.is_numeric_dtype(df[column]):

            median = df[column].median()

            df[column] = df[column].fillna(median)

        else:

            mode = df[column].mode()

            if not mode.empty:
                df[column] = df[column].fillna(mode.iloc[0])

    missing_after = int(df.isna().sum().sum())

    cleaned_rows = len(df)

    output = Path(output_path)

    if output.suffix.lower() == ".csv":
        df.to_csv(output, index=False)

    else:
        df.to_excel(output, index=False)

    return {
        "dataframe": df,
        "summary": {
            "original_rows": original_rows,
            "cleaned_rows": cleaned_rows,
            "duplicates_removed": duplicate_count,
            "missing_before": missing_before,
            "missing_after": missing_after,
            "saved_to": str(output),
        },
    }