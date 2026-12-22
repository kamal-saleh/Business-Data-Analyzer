import pandas as pd

from business_data_analyzer.reporter import create_summary_report
from business_data_analyzer.reporter import save_summary_report
from business_data_analyzer.reporter import save_dataframe_report

def test_create_summary_report():
    report = create_summary_report(600, 3, 200)

    assert isinstance(report, str)
    assert report == f"""BUSINESS DATA ANALYZER
SUMMARY REPORT

Total Revenue: 600
Total Orders: 3
Average Order Value: 200"""
    
def test_save_summary_report(tmp_path):
    report = create_summary_report(600, 3, 200)
    file_path = tmp_path / "reports" / "summary_report.txt"
    save_summary_report(report, file_path)
    
    assert file_path.exists()
    assert report == file_path.read_text(encoding="utf-8")

def test_save_dataframe_report(tmp_path):
    data = {
        'product': ['A', 'B', 'C'],
        'total_amount': [150, 200, 300]
    }
    df = pd.DataFrame(data)
    df_original = df.copy()
    file_path = tmp_path / "reports" / "sales.csv"
    save_dataframe_report(df, file_path)
    saved_df = pd.read_csv(file_path)
    
    assert file_path.exists()
    assert saved_df.equals(df)
    assert df.equals(df_original)
