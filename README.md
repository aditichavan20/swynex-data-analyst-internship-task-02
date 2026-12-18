# Swynex Technologies – Data Analyst Internship | Task 02

## Analyze Sales and Margins

This repository contains the completed Task 02 analysis for the Swynex Technologies Data Analyst Internship. The assignment uses a fictional retail practice dataset and is not a real client engagement.

## Deliverables

- `reports/sales-and-margin-analysis.xlsx` – completed analysis workbook with executive summary, monthly, category, region, month-category and month-region-category analysis, cleaned data, reconciliation, validation and methodology.
- `reports/findings-report.pdf` – readable findings report with numerical insights and KPI definitions.
- `data/raw/retail-sales-raw.csv` – original supplied input (525 rows).
- `data/raw/data-dictionary.csv` – supplied field definitions.
- `data/processed/retail-sales-clean.csv` – accepted cleaned input carried forward from Task 01 (483 rows).
- `data/processed/quarantined_records.csv` – 17 unique rows excluded by Task 01 cleaning.
- `data/processed/exact_duplicate_records_removed.csv` – 25 exact duplicate rows removed.
- `data/processed/*summary.csv` – reusable KPI summary tables.
- `data/processed/validation-results.csv` and `validation-template-completed.csv` – completed validation template.
- `logs/validation_results.txt` – execution evidence for all three tests.
- `src/analyze_sales.py` and `tests/test_analyze_sales.py` – reproducible analysis code and automated tests.

## Tools

Python, pandas, NumPy, openpyxl, Excel-compatible XLSX, CSV, and PDF.

## Method

1. Preserve the original raw CSV without overwriting it.
2. Carry forward the accepted clean rows from Task 01. The documented Task 01 process removes exact duplicates, standardizes category labels, strictly parses dates, and quarantines missing unit prices or invalid dates.
3. Calculate sales and cost only for valid rows where `returned = 0`.
4. Calculate gross profit as net sales minus cost.
5. Group results by month, category, region, month-category, and month-region-category.
6. Calculate return rate using returned valid transactions divided by all valid transactions in the same group.
7. Run and record three validation cases.

## KPI definitions

- **Net sales** = sum(quantity × unit_price) for valid non-returned rows.
- **Cost** = sum(quantity × unit_cost) for the same rows.
- **Gross profit** = net sales − cost.
- **Gross margin %** = gross profit ÷ net sales × 100; N/A if net sales is zero.
- **Return rate %** = returned valid transactions ÷ all valid transactions × 100.

Returned rows remain in the valid transaction count and return-rate denominator, but are excluded from net sales and cost.

## Key results

- Accepted valid transactions: **483**
- Returned valid transactions: **39**
- Net sales: **699,180.00 source units**
- Gross profit: **244,662.88 source units**
- Gross margin: **34.99%**
- Return rate: **8.07%**

## Data reconciliation

`525 raw rows = 25 exact duplicate rows removed + 17 unique rows quarantined + 483 accepted clean rows.`

## Validation

The three required scenarios are recorded with expected results, observed results, pass/fail status and evidence:

- **T01 – Normal input:** confirms 483 accepted rows, 39 returned rows, net sales of 699,180.00 and gross profit of 244,662.88.
- **T02 – Empty input:** confirms the analysis rejects an empty dataset with a clear `ValueError`.
- **T03 – Constraint violation:** confirms a returned flag outside `(0, 1)` is rejected.

Run automated tests from the repository root:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Rebuild summary workbooks from the Task 01 cleaned CSV:

```bash
python src/analyze_sales.py
```

The script writes `reports/sales-and-margin-analysis-rebuilt.xlsx`.

## Assumptions and limitations

- The supplied KPI definitions and Task 02 learning guide are followed.
- `returned = 1` means the transaction is excluded from sales and cost calculations.
- The accepted Task 01 cleaned dataset is used; missing prices are not imputed.
- The supplied data dictionary does not specify a currency. Values are reported in **source units**, without a currency symbol.
- The dataset is fictional/synthetic and must not be interpreted as actual business performance.
- The analysis covers the dates available in the supplied data (January–May 2026).

## Repository structure

```text
swynex-task-02-analyze-sales-margins/
├── data/
│   ├── raw/
│   └── processed/
├── logs/
├── reports/
├── src/
├── tests/
├── validation-template-completed.csv
├── requirements.txt
└── README.md
```
