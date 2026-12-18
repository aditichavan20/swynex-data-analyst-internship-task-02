from pathlib import Path
import pandas as pd
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "processed" / "retail-sales-clean.csv"
OUTPUT = ROOT / "reports" / "sales-and-margin-analysis-rebuilt.xlsx"

def validate_input(df):
    if df is None or df.empty:
        raise ValueError("Input dataset is empty.")
    required = {"order_id", "date", "region", "category", "quantity", "unit_price", "unit_cost", "returned"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))
    if not df["returned"].isin([0, 1]).all():
        raise ValueError("returned must contain only 0 or 1.")
    if (df["quantity"] <= 0).any():
        raise ValueError("quantity must be greater than zero.")
    if df[["quantity", "unit_price", "unit_cost"]].isna().any().any():
        raise ValueError("Quantity, unit_price and unit_cost cannot be missing.")

def prepare_analysis(df):
    validate_input(df)
    x = df.copy()
    x["date"] = pd.to_datetime(x["date"], format="%Y-%m-%d", errors="raise")
    x["month"] = x["date"].dt.to_period("M").astype(str)
    x["net_sales"] = np.where(x["returned"].eq(0), x["quantity"] * x["unit_price"], 0.0)
    x["cost"] = np.where(x["returned"].eq(0), x["quantity"] * x["unit_cost"], 0.0)
    x["gross_profit"] = x["net_sales"] - x["cost"]
    return x

def summarize(df, keys):
    result = df.groupby(keys, dropna=False).agg(
        valid_transactions=("order_id", "count"),
        returned_transactions=("returned", "sum"),
        net_sales=("net_sales", "sum"),
        cost=("cost", "sum"),
        gross_profit=("gross_profit", "sum")
    ).reset_index()
    result["gross_margin_pct"] = np.where(
        result["net_sales"] != 0, result["gross_profit"] / result["net_sales"] * 100, np.nan
    )
    result["return_rate_pct"] = result["returned_transactions"] / result["valid_transactions"] * 100
    return result

def main():
    df = pd.read_csv(INPUT)
    analyzed = prepare_analysis(df)
    summaries = {
        "Monthly Summary": summarize(analyzed, ["month"]),
        "Category Summary": summarize(analyzed, ["category"]),
        "Region Summary": summarize(analyzed, ["region"]),
        "Month-Category": summarize(analyzed, ["month", "category"]),
        "Month-Region-Category": summarize(analyzed, ["month", "region", "category"]),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(OUTPUT, engine="openpyxl") as writer:
        for sheet, summary in summaries.items():
            summary.to_excel(writer, sheet_name=sheet, index=False)
        analyzed.to_excel(writer, sheet_name="Calculated Data", index=False)
    print(f"Saved: {OUTPUT}")
    print(f"Accepted rows: {len(analyzed)}")
    print(f"Net sales: {analyzed['net_sales'].sum():.2f}")
    print(f"Gross profit: {analyzed['gross_profit'].sum():.2f}")

if __name__ == "__main__":
    main()
