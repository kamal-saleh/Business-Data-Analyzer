# Business Data Analyzer

A modular Python console application for loading, inspecting, cleaning, analyzing, and reporting sales data.

> **Project status:** V1.0 final validation and release preparation

## Overview

Business Data Analyzer turns a raw sales dataset into useful summaries and exportable reports. The project is organized into focused Python modules so that loading, inspection, cleaning, transformation, analysis, and reporting responsibilities remain separate.

Version 1.0 is a **console application**. It does not include a graphical or web interface.

## V1.0 Features

- **Data loading:** Read the sales dataset from `data/raw/sales.csv`.
- **Input validation:** Check that all required columns are present and that `quantity` and `unit_price` contain numeric data.
- **Data inspection:** Display the dataset shape, column names, data types, missing-value counts, and duplicate-row count.
- **Data cleaning:** Remove duplicate rows, convert the order-date column to datetime, and remove rows with missing values (including invalid dates after conversion).
- **Data transformation:** Calculate `total_amount` and extract `order_year` and `order_month` from the order date.
- **Data analysis:** Calculate:
  - Revenue by product
  - Revenue by region
  - Revenue by month
  - Quantity by product
  - Average order value
  - Total revenue
  - Total orders
- **Reporting and export:** Generate a text summary report and export four analysis results to CSV files.
- **Automated tests:** Use pytest to test the individual modules and important data-validation and reporting behaviors.

## Input Data

The application expects a tab-delimited sales file at:

`data/raw/sales.csv`

The required columns are:

| Column | Description |
|---|---|
| `order_id` | Order identifier |
| `order_date` | Order date |
| `customer_id` | Customer identifier |
| `region` | Sales region |
| `product` | Product name or identifier |
| `quantity` | Quantity sold; must be numeric |
| `unit_price` | Price per unit; must be numeric |

The loader validates the required columns and the numeric types of `quantity` and `unit_price`. Invalid or missing order dates are converted to missing datetime values and their rows are removed during cleaning.

## Project Structure

```text
Business-Data-Analyzer/
├── data/
│   └── raw/
│       └── sales.csv
├── reports/
│   ├── summary_report.txt
│   ├── revenue_by_product.csv
│   ├── revenue_by_region.csv
│   ├── revenue_by_month.csv
│   └── quantity_by_product.csv
├── src/
│   └── business_data_analyzer/
│       ├── __init__.py
│       ├── loader.py
│       ├── inspector.py
│       ├── cleaner.py
│       ├── transformer.py
│       ├── analyzer.py
│       └── reporter.py
├── tests/
│   ├── test_loader.py
│   ├── test_cleaner.py
│   ├── test_transformer.py
│   ├── test_analyzer.py
│   └── test_reporter.py
├── main.py
├── requirements.txt
├── requirements-dev.txt
├── README.md
└── .gitignore
```

The `reports/` directory and its output files are created when the application runs.

## Getting Started

### 1. Create and activate a virtual environment

On Windows PowerShell, from the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

Install the application dependencies:

```powershell
python -m pip install -r requirements.txt
```

To install the development and testing dependencies as well:

```powershell
python -m pip install -r requirements-dev.txt
```

### 3. Run the application

The package is located under `src/`. In Windows PowerShell, set `PYTHONPATH` from the project root and run:

```powershell
$env:PYTHONPATH = "$PWD\src"
python main.py
```

The application loads the sales data, inspects and processes it, performs the analyses, and writes the reports to `reports/`.

## Running Tests

With the virtual environment activated and development dependencies installed, run:

```powershell
$env:PYTHONPATH = "$PWD\src"
python -m pytest
```

## Generated Reports

Running `main.py` generates these files:

| Output file | Contents |
|---|---|
| `reports/summary_report.txt` | Total revenue, total orders, and average order value |
| `reports/revenue_by_product.csv` | Revenue grouped by product |
| `reports/revenue_by_region.csv` | Revenue grouped by region |
| `reports/revenue_by_month.csv` | Revenue grouped by year and month |
| `reports/quantity_by_product.csv` | Quantity grouped by product |

## Roadmap

- **V1.0 — CSV Sales Analysis:** Core loading, validation, inspection, cleaning, transformation, analysis, reporting, and console integration.
- **V2.0 — SQL Integration:** Extend the data workflow to support data stored in a SQL database. A web interface using Streamlit may also be considered for a future release.

## Versioning

Completed milestones are tracked with version tags and GitHub Releases. The target release for this milestone is `v1.0.0`.

---

Built as a practical Python and data-analysis portfolio project.
