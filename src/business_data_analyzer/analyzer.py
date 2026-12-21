

def calculate_revenue_by_product(df):
    revenue_df = df.groupby('product')['total_amount'].sum().reset_index()
    revenue_df = revenue_df.sort_values(by='total_amount', ascending=False)
    return revenue_df

def calculate_revenue_by_region(df):
    revenue_df = df.groupby('region')['total_amount'].sum().reset_index()
    revenue_df = revenue_df.sort_values(by='total_amount', ascending=False)
    return revenue_df

def calculate_revenue_by_month(df):
    revenue_df = df.groupby(['order_year', 'order_month'])['total_amount'].sum().reset_index()
    revenue_df = revenue_df.sort_values(by=['order_year', 'order_month'], ascending=True)
    return revenue_df

def calculate_quantity_by_product(df):
    quantity_df = df.groupby('product')['quantity'].sum().reset_index()
    quantity_df = quantity_df.sort_values(by='quantity', ascending=False)
    return quantity_df

def calculate_average_order_value(df):
    orders_df = df.groupby('order_id')['total_amount'].sum().reset_index()
    average_order = orders_df['total_amount'].mean()
    return average_order

def calculate_total_revenue(df):
    total_revenue = df['total_amount'].sum()
    return total_revenue

def calculate_total_orders(df):
    numbers_unique_orders = df['order_id'].nunique()
    return numbers_unique_orders
