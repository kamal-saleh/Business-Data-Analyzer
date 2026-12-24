import pandas as pd


def load_csv(file_path):
    data = pd.read_csv(file_path, sep="\t")

    required_columns = [
    'order_id',
    'order_date',
    'customer_id',
    'region',
    'product',
    'quantity',
    'unit_price'
    ]

    numeric_columns = ['quantity', 'unit_price']

    missing_columns = []

    for column in required_columns:
        if column not in data.columns:
            missing_columns.append(column)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    invalid_type_columns = []

    for column in numeric_columns:
        if not pd.api.types.is_numeric_dtype(data[column]):
            invalid_type_columns.append(column)

    if invalid_type_columns:
        raise ValueError(f"Columns must be numeric: {invalid_type_columns}")

    return data
