

def inspect_data(df):
    print("DataFrame shape:\n", df.shape, "\n")
    print("DataFrame columns:\n", df.columns.tolist(), "\n")
    print("DataFrame dtypes:\n", df.dtypes, "\n")
    print("Missing values per column:\n", df.isnull().sum(), "\n")
    print("Duplicate rows:\n", df.duplicated().sum(), "\n") 