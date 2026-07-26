import math
import numpy as np
import pandas as pd


def clean_json(obj):
    """
    Recursively replace NaN/Infinity with None so FastAPI can serialize it.
    """

    if isinstance(obj, dict):
        return {k: clean_json(v) for k, v in obj.items()}

    if isinstance(obj, list):
        return [clean_json(v) for v in obj]

    if isinstance(obj, tuple):
        return tuple(clean_json(v) for v in obj)

    if isinstance(obj, np.integer):
        return int(obj)

    if isinstance(obj, np.floating):
        obj = float(obj)

    if isinstance(obj, float):
        if math.isnan(obj) or math.isinf(obj):
            return None

    return obj


def profile_dataset(df: pd.DataFrame):
    """Generate a complete profile of the dataset."""

    # Missing values
    missing = df.isnull().sum().to_dict()

    # Data types
    dtypes = {col: str(dtype) for col, dtype in df.dtypes.items()}

    # Memory usage
    memory = round(df.memory_usage(deep=True).sum() / (1024 * 1024), 2)

    # Duplicate rows
    duplicates = int(df.duplicated().sum())

    # Numeric summary
    numeric_summary = {}

    numeric_cols = df.select_dtypes(include=["number"])

    if not numeric_cols.empty:
        numeric_summary = (
            numeric_cols
            .describe()
            .round(2)
            .to_dict()
        )

    # Categorical summary
    categorical_summary = {}

    cat_cols = df.select_dtypes(include=["object", "category"])

    for col in cat_cols.columns:
        categorical_summary[col] = {
            "unique": int(df[col].nunique(dropna=True)),
            "top": (
                None
                if df[col].mode().empty
                else str(df[col].mode()[0])
            ),
        }

    profile = {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": df.columns.tolist(),
        "data_types": dtypes,
        "missing_values": missing,
        "duplicates": duplicates,
        "memory_usage_mb": memory,
        "numeric_summary": numeric_summary,
        "categorical_summary": categorical_summary,
    }

    return clean_json(profile)