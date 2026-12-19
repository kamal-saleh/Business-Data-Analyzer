

def remove_duplicates(df):
    return df.drop_duplicates()

def drop_missing_values(df):
    return df.dropna()

def fill_missing_values(df, value):
    return df.fillna(value)