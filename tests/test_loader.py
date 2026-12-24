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

def test_load_csv_missing_required_columns(tmp_path):
    data = {
        'order_id': [101, 102],
        'order_date': ['2026-01-10', '2026-01-11'],
        'customer_id': [1, 2],
        'region': ['North', 'South'],
        'product': ['A', 'B'],
        'quantity': [2, 3]
    }

    df = pd.DataFrame(data)

    file_path = tmp_path / "sales.csv"
    df.to_csv(file_path, sep="\t", index=False)

    with pytest.raises(ValueError):
        load_csv(file_path)

def test_load_csv_invalid_numeric_columns(tmp_path):
    data = {
    'order_id': [101, 102, 103],
    'order_date': ['2026-01-10', '2026-01-11', '2026-01-12'],
    'customer_id': [1, 2, 3],
    'region': ['North', 'South', 'East'],
    'product': ['A', 'B', 'C'],
    'quantity': [2, 'three', 4],
    'unit_price': [150, 200, 300]
    }

    df = pd.DataFrame(data)

    file_path = tmp_path / "sales.csv"
    df.to_csv(file_path, sep="\t", index=False)

    with pytest.raises(ValueError):
        load_csv(file_path)

def test_load_csv_empty_file(tmp_path):
    file_path = tmp_path / "empty.csv"
    file_path.write_text("", encoding="utf-8")

    with pytest.raises(pd.errors.EmptyDataError):
        load_csv(file_path)