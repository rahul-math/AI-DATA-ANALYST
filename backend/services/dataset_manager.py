import pandas as pd


class DatasetManager:
    def __init__(self):
        self._df = None
        self._filename = None

    def set_dataset(self, df: pd.DataFrame, filename: str):
        self._df = df
        self._filename = filename

    def get_dataset(self):
        return self._df

    def get_filename(self):
        return self._filename

    def has_dataset(self):
        return self._df is not None

    def clear(self):
        self._df = None
        self._filename = None


dataset_manager = DatasetManager()