

def add_total_amount(df):
    if 'quantity' not in df.columns or 'unit_price' not in df.columns:
        raise ValueError("DataFrame must contain 'quantity' and 'unit_price' columns.")
    df_copy = df.copy()
    df_copy['total_amount'] = df_copy['quantity'] * df_copy['unit_price']
    
    return df_copy

def add_date_parts(df):
    df_copy = df.copy()
    df_copy['order_year'] = df['order_date'].dt.year
    df_copy['order_month'] = df['order_date'].dt.month
    return df_copy