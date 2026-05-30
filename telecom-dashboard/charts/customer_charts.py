import pandas as pd


def age_histogram(df: pd.DataFrame):
    return df["age"].plot.hist(bins=12)
