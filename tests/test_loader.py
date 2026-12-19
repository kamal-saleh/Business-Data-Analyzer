import pandas as pd
import pytest

from business_data_analyzer.loader import load_csv

def test_load_csv():
    df = load_csv("data/raw/sales.csv")
    assert isinstance(df, pd.DataFrame)
    print("DataFrame loaded successfully with shape:", df.shape)
    assert df.shape == (5, 7)

def test_load_csv_invalid_file():
    with pytest.raises(FileNotFoundError):
        load_csv("data/raw/non_existent_file.csv")

def test_load_csv_columns():
    df = load_csv("data/raw/sales.csv")
    expected_columns = ['order_id', 'order_date', 'customer_id', 'region', 'product', 'quantity', 'unit_price']
    assert list(df.columns) == expected_columns
