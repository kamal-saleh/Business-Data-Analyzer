import pandas as pd

from business_data_analyzer.cleaner import remove_duplicates
from business_data_analyzer.cleaner import drop_missing_values
from business_data_analyzer.cleaner import fill_missing_values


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