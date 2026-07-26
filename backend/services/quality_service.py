import numpy as np
import pandas as pd


class QualityService:

    @staticmethod
    def count_duplicates(df: pd.DataFrame):
        return int(df.duplicated().sum())

    @staticmethod
    def count_missing(df: pd.DataFrame):

        missing_per_column = (
            df.isna()
            .sum()
            .sort_values(ascending=False)
            .to_dict()
        )

        total_missing = int(df.isna().sum().sum())

        return {
            "total": total_missing,
            "by_column": missing_per_column,
        }

    @staticmethod
    def constant_columns(df: pd.DataFrame):

        constant = []

        for col in df.columns:

            if df[col].nunique(dropna=False) <= 1:
                constant.append(col)

        return constant

    @staticmethod
    def numeric_columns(df: pd.DataFrame):

        return df.select_dtypes(
            include=np.number
        ).columns.tolist()

    @staticmethod
    def negative_values(df: pd.DataFrame):

        negatives = {}

        numeric = QualityService.numeric_columns(df)

        for col in numeric:

            count = int((df[col] < 0).sum())

            if count > 0:
                negatives[col] = count

        total = sum(negatives.values())

        return {
            "total": total,
            "columns": negatives,
        }

    @staticmethod
    def outliers(df: pd.DataFrame):

        numeric = QualityService.numeric_columns(df)

        result = {}

        total = 0

        for col in numeric:

            series = df[col].dropna()

            if len(series) < 5:
                continue

            q1 = series.quantile(0.25)
            q3 = series.quantile(0.75)

            iqr = q3 - q1

            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr

            count = int(
                ((series < lower) | (series > upper)).sum()
            )

            if count > 0:
                result[col] = count
                total += count

        return {
            "total": total,
            "columns": result,
        }

    @staticmethod
    def correlations(df: pd.DataFrame):

        numeric = QualityService.numeric_columns(df)

        if len(numeric) < 2:

            return []

        corr = (
            df[numeric]
            .corr()
            .abs()
        )

        pairs = []

        for i in range(len(corr.columns)):
            for j in range(i + 1, len(corr.columns)):

                value = corr.iloc[i, j]

                if value >= 0.90:

                    pairs.append({
                        "column1": corr.columns[i],
                        "column2": corr.columns[j],
                        "correlation": round(float(value), 3)
                    })

        return pairs

    @staticmethod
    def quality_score(report):

        score = 100

        if report["duplicates"] > 0:
            score -= 10

        if report["missing"]["total"] > 0:
            score -= 15

        if report["outliers"]["total"] > 0:
            score -= 10

        if report["negative_values"]["total"] > 0:
            score -= 10

        if len(report["constant_columns"]) > 0:
            score -= 5

        if len(report["correlations"]) > 0:
            score -= 10

        return max(score, 0)

    @staticmethod
    def recommendations(report):

        rec = []

        if report["duplicates"] > 0:
            rec.append(
                "Remove duplicate rows before analysis."
            )

        if report["missing"]["total"] > 0:
            rec.append(
                "Handle missing values using mean, median, or mode."
            )

        if report["outliers"]["total"] > 0:
            rec.append(
                "Review outliers to identify data entry errors or exceptional observations."
            )

        if report["negative_values"]["total"] > 0:
            rec.append(
                "Inspect negative numeric values for possible anomalies."
            )

        if len(report["correlations"]) > 0:
            rec.append(
                "Highly correlated columns may contain redundant information."
            )

        if len(report["constant_columns"]) > 0:
            rec.append(
                "Remove constant columns since they do not contribute useful information."
            )

        if len(rec) == 0:

            rec.append(
                "Dataset quality is excellent. No significant issues were detected."
            )

        return rec

    @staticmethod
    def analyze(df: pd.DataFrame):

        report = {}

        report["rows"] = len(df)

        report["columns"] = len(df.columns)

        report["duplicates"] = (
            QualityService.count_duplicates(df)
        )

        report["missing"] = (
            QualityService.count_missing(df)
        )

        report["constant_columns"] = (
            QualityService.constant_columns(df)
        )

        report["negative_values"] = (
            QualityService.negative_values(df)
        )

        report["outliers"] = (
            QualityService.outliers(df)
        )

        report["correlations"] = (
            QualityService.correlations(df)
        )

        report["quality_score"] = (
            QualityService.quality_score(report)
        )

        report["recommendations"] = (
            QualityService.recommendations(report)
        )

        return report