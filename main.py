from business_data_analyzer.loader import load_csv
from business_data_analyzer.inspector import inspect_data
from business_data_analyzer.cleaner import remove_duplicates, drop_missing_values, convert_date_column
from business_data_analyzer.transformer import add_total_amount, add_date_parts
from business_data_analyzer.analyzer import calculate_revenue_by_product
from business_data_analyzer.analyzer import calculate_revenue_by_region
from business_data_analyzer.analyzer import calculate_revenue_by_month
from business_data_analyzer.analyzer import calculate_quantity_by_product
from business_data_analyzer.analyzer import calculate_average_order_value
from business_data_analyzer.analyzer import calculate_total_revenue
from business_data_analyzer.analyzer import calculate_total_orders
from business_data_analyzer.reporter import create_summary_report,save_summary_report,save_dataframe_report

df = load_csv("data/raw/sales.csv")

inspect_data(df)

df = remove_duplicates(df)
df = drop_missing_values(df)
df = convert_date_column(df, 'order_date')
df = add_total_amount(df)
df = add_date_parts(df)

revenue_by_product = calculate_revenue_by_product(df)
revenue_by_region = calculate_revenue_by_region(df)
revenue_by_month = calculate_revenue_by_month(df)
quantity_by_product = calculate_quantity_by_product(df)

average_order_value = calculate_average_order_value(df)
total_revenue = calculate_total_revenue(df)
total_orders = calculate_total_orders(df)

summary_report = create_summary_report(total_revenue, total_orders, average_order_value)
save_summary_report(summary_report, "reports/summary_report.txt")

save_dataframe_report(revenue_by_product, "reports/revenue_by_product.csv")
save_dataframe_report(revenue_by_region, "reports/revenue_by_region.csv")
save_dataframe_report(revenue_by_month, "reports/revenue_by_month.csv")
save_dataframe_report(quantity_by_product, "reports/quantity_by_product.csv")
