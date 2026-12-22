from pathlib import Path


def create_summary_report(total_revenue, total_orders, average_order_value):
    report = f"""BUSINESS DATA ANALYZER
SUMMARY REPORT

Total Revenue: {total_revenue}
Total Orders: {total_orders}
Average Order Value: {average_order_value}"""
    return report

def save_summary_report(report, file_path):
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(report)

def save_dataframe_report(dataframe, file_path):
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    dataframe.to_csv(file_path, index=False, encoding="utf-8")
