import pandas as pd


def standardize_dates(df, column):
    df[column] = pd.to_datetime(df[column], errors="coerce").dt.strftime("%Y-%m-%d")
    return df


def standardize_numeric(df, column):
    df[column] = pd.to_numeric(df[column], errors="coerce")
    return df
