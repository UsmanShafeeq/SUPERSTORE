import pandas as pd
import numpy as np


class DataCleaner:

    def __init__(self, df):
        self.df = df.copy()

    def clean(self):
        self._remove_duplicates()
        self._handle_missing()
        self._clean_dates()
        self._clean_numbers()
        return self.df

    def _remove_duplicates(self):
        self.df = self.df.drop_duplicates()

    def _handle_missing(self):
        self.df.replace(["", " ", "NA", "N/A"], np.nan, inplace=True)
        self.df = self.df.fillna("UNKNOWN")

    def _clean_dates(self):
        self.df["Order Date"] = pd.to_datetime(self.df["Order Date"], errors="coerce")
        self.df["Ship Date"] = pd.to_datetime(self.df["Ship Date"], errors="coerce")
        self.df = self.df.dropna(subset=["Order Date", "Ship Date"])

    def _clean_numbers(self):
        self.df["Sales"] = pd.to_numeric(self.df["Sales"], errors="coerce")
        self.df = self.df.dropna(subset=["Sales"])
        self.df = self.df[self.df["Sales"] > 0]
