import pandas as pd
import pytest

from business_data_analyzer.transformer import add_total_amount
from business_data_analyzer.transformer import add_date_parts

def test_add_total_amount():
    data = {
        'quantity': [2, 3, 5],
        'unit_price': [10.0, 15.0, 20.0]
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    result_df = add_total_amount(df)

    assert isinstance(result_df, pd.DataFrame)
    assert result_df['total_amount'].tolist() == [20.0, 45.0, 100.0]
    assert 'total_amount' in result_df.columns
    assert result_df.shape[1] == df.shape[1] + 1  # One additional column
    assert result_df.shape[0] == df.shape[0]  # Same number of rows
    assert df.equals(df_original)  # Ensure the original DataFrame is not modified

def test_add_total_amount_missing_columns():
    df = pd.DataFrame({'quantity': [2, 3, 5]})
    with pytest.raises(ValueError):
        add_total_amount(df)

def test_add_date_parts():
    data = {
        'order_date': pd.to_datetime(['2021-01-01', '2021-02-15', '2021-03-20'])
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    result_df = add_date_parts(df)

    assert isinstance(result_df, pd.DataFrame)
    assert result_df['order_year'].tolist() == [2021, 2021, 2021]
    assert result_df['order_month'].tolist() == [1, 2, 3]
    assert result_df.shape[1] == df.shape[1] + 2  # Two additional columns
    assert result_df.shape[0] == df.shape[0]  # Same number of rows
    assert df.equals(df_original)  # Ensure the original DataFrame is not modified
