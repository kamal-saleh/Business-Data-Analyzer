import pandas as pd

from business_data_analyzer.analyzer import calculate_revenue_by_product
from business_data_analyzer.analyzer import calculate_revenue_by_region
from business_data_analyzer.analyzer import calculate_revenue_by_month
from business_data_analyzer.analyzer import calculate_quantity_by_product
from business_data_analyzer.analyzer import calculate_average_order_value
from business_data_analyzer.analyzer import calculate_total_revenue
from business_data_analyzer.analyzer import calculate_total_orders

def test_calculate_revenue_by_product():
    data = {
        'product': ['A', 'B', 'A', 'C', 'B'],
        'total_amount': [100, 200, 150, 300, 250]
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    result_df = calculate_revenue_by_product(df)

    assert isinstance(result_df, pd.DataFrame)
    assert result_df['total_amount'].tolist() == [450, 300, 250]
    assert result_df['product'].tolist() == ['B', 'C', 'A']
    assert result_df['product'].nunique() == df['product'].nunique()
    assert df.equals(df_original)

def test_calculate_revenue_by_region():
    data = {
        'region': ['North', 'South', 'North', 'East', 'South'],
        'total_amount': [100, 200, 150, 300, 250]
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    result_df = calculate_revenue_by_region(df)

    assert isinstance(result_df, pd.DataFrame)
    assert result_df['total_amount'].tolist() == [450, 300, 250]
    assert result_df['region'].tolist() == ['South', 'East', 'North']
    assert result_df['region'].nunique() == df['region'].nunique()
    assert df.equals(df_original)

def test_calculate_revenue_by_month():
    data = {
        'order_year': [2025, 2025, 2025, 2026, 2026],
        'order_month': [1, 1, 2, 1, 1],
        'total_amount': [100, 150, 200, 300, 50]
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    result_df = calculate_revenue_by_month(df)

    assert isinstance(result_df, pd.DataFrame)
    assert result_df['total_amount'].tolist() == [250, 200, 350]
    assert result_df[['order_year', 'order_month']].values.tolist() == [[2025, 1],[2025, 2],[2026, 1]]
    unique_months = df[['order_year', 'order_month']].drop_duplicates()
    assert len(unique_months) == len(result_df)
    assert df.equals(df_original)

def test_calculate_quantity_by_product():
    data = {
        'product': ['A', 'B', 'A', 'C', 'B'],
        'quantity': [2, 5, 3, 4, 1]
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    result_df = calculate_quantity_by_product(df)

    assert isinstance(result_df, pd.DataFrame)
    assert result_df['quantity'].tolist() == [6, 5, 4]
    assert result_df['product'].tolist() == ['B', 'A', 'C']
    assert result_df['product'].nunique() == df['product'].nunique()
    assert df.equals(df_original)

def test_calculate_average_order_value():
    data = {
        'order_id': ['101', '101', '102', '103', '103'],
        'total_amount': [100, 50, 200, 100, 150]
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    average_order = calculate_average_order_value(df)

    assert average_order == 200
    assert not isinstance(average_order, pd.DataFrame)
    assert df.equals(df_original)

def test_calculate_total_revenue():
    data = {
        'total_amount': [100, 50, 200, 100, 150]
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    total_revenue = calculate_total_revenue(df)

    assert total_revenue == 600
    assert not isinstance(total_revenue, pd.DataFrame)
    assert df.equals(df_original)

def test_calculate_total_orders():
    data = {
        'order_id': ['101', '101', '102', '103', '103']
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    numbers_unique_orders = calculate_total_orders(df)

    assert numbers_unique_orders == 3
    assert not isinstance(numbers_unique_orders, pd.DataFrame)
    assert df.equals(df_original)
