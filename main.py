from business_data_analyzer.loader import load_csv
from business_data_analyzer.inspector import inspect_data

df = load_csv("data/raw/sales.csv")
inspect_data(df)