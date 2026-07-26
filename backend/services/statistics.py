import pandas as pd


def generate_statistics(df: pd.DataFrame):

    numeric = df.select_dtypes(include="number")

    statistics = {}

    for column in numeric.columns:

        series = numeric[column].dropna()

        if len(series) == 0:
            continue

        statistics[column] = {
            "count": int(series.count()),
            "mean": round(float(series.mean()), 2),
            "median": round(float(series.median()), 2),
            "mode": (
                None
                if series.mode().empty
                else round(float(series.mode()[0]), 2)
            ),
            "std": round(float(series.std()), 2),
            "variance": round(float(series.var()), 2),
            "min": round(float(series.min()), 2),
            "max": round(float(series.max()), 2),
            "q1": round(float(series.quantile(0.25)), 2),
            "q2": round(float(series.quantile(0.50)), 2),
            "q3": round(float(series.quantile(0.75)), 2),
            "skewness": round(float(series.skew()), 2),
            "kurtosis": round(float(series.kurt()), 2),
        }

    correlation = {}

    if len(numeric.columns) > 1:
        correlation = numeric.corr().round(3).to_dict()

    return {
        "statistics": statistics,
        "correlation": correlation
    }