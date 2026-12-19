import pandas as pd

def remove_duplicates(df):
    return df.drop_duplicates()

def drop_missing_values(df):
    return df.dropna()

def fill_missing_values(df, value):
    return df.fillna(value)

def convert_date_column(df, column_name):
    df_copy = df.copy()
    df_copy[column_name] = pd.to_datetime(df_copy[column_name], errors='coerce')
    return df_copy