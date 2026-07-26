from pathlib import Path

import pandas as pd


def load_dataset(path: str):
    file_path = Path(path)

    if file_path.suffix.lower() == ".csv":
        return pd.read_csv(file_path)

    if file_path.suffix.lower() == ".xlsx":
        return pd.read_excel(file_path)

    raise ValueError("Unsupported file type.")