import pandas as pd

from business_data_analyzer.cleaner import remove_duplicates
from business_data_analyzer.cleaner import drop_missing_values
from business_data_analyzer.cleaner import fill_missing_values
from business_data_analyzer.cleaner import convert_date_column

def test_remove_duplicates():
    data = {
        'A': [1, 2, 2, 3],
        'B': ['x', 'y', 'y', 'z']
    }
    df = pd.DataFrame(data)
    df_cleaned = remove_duplicates(df)
    
    assert isinstance(df_cleaned, pd.DataFrame)
    assert df_cleaned.shape == (3, 2)
    assert df.shape == (4, 2)

def test_drop_missing_values():
    data = {
        'A': [1, None, 3],
        'B': ['x', None, 'z']
    }
    df = pd.DataFrame(data)
    df_cleaned = drop_missing_values(df)
    
    assert isinstance(df_cleaned, pd.DataFrame)
    assert df_cleaned.shape == (2, 2)
    assert df.shape == (3, 2)

def test_fill_missing_values():
    data = {
        'A': [1, None, 3],
        'B': ['x', None, 'z']
    }
    df = pd.DataFrame(data)
    df_filled = fill_missing_values(df, value=0)
    
    assert isinstance(df_filled, pd.DataFrame)
    assert df_filled.isnull().sum().sum() == 0
    assert df.isnull().sum().sum() == 2
    assert df_filled.loc[1, 'A'] == 0
    assert df_filled.loc[1, 'B'] == 0

def test_convert_date_column():
    data = {
        'date': ['2021-01-01', '2021-02-01', 'invalid_date'],
        'value': [10, 20, 30]
    }
    df = pd.DataFrame(data)
    df_converted = convert_date_column(df, 'date')
    
    assert isinstance(df_converted, pd.DataFrame)
    assert df_converted['date'].dtype == 'datetime64[us]'
    assert df['date'].dtype == 'str'
    assert df_converted.shape == df.shape
    assert pd.isnull(df_converted.loc[2, 'date'])  # The invalid date should be NaT
    assert df.loc[2, 'date'] == 'invalid_date'

def test_convert_and_drop_invalid_dates():
    data = {
        'order_date': ['2026-01-10', 'invalid_date', '2026-01-12'],
        'quantity': [2, 3, 4]
    }

    df = pd.DataFrame(data)
    df_original = df.copy()

    converted_df = convert_date_column(df, 'order_date')
    result_df = drop_missing_values(converted_df)

    assert isinstance(result_df, pd.DataFrame)
    assert len(result_df) == 2 #Rows
    assert result_df.shape[1] == 2 #Columns
    assert len(result_df.columns) == 2 #Columns
    assert result_df['order_date'].notna().all()
    assert result_df['order_date'].dt.strftime('%Y-%m-%d').tolist() == [
    '2026-01-10', '2026-01-12'
    ]
    assert df.equals(df_original)