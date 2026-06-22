"""
Story 1: Data Cleaning Pipeline
Rules R1-R8 applied sequentially to clean raw used car data
"""

import pandas as pd
import numpy as np
from pathlib import Path
import sys
import time


def print_report(message: str, report_lines: list) -> None:
    """In ra console và thêm vào report log"""
    print(message)
    report_lines.append(message)


def clean_data():
    """
    Clean raw data using 8 rules:
    R1: Filter seller == "privat"
    R2: Filter offerType == "Angebot"
    R3: Filter 1950 <= yearOfRegistration <= 2016
    R4: Filter price != 0
    R5: Filter price <= 150000
    R6: Filter 30 <= powerPS <= 600
    R7: Convert date columns to datetime and drop NaT rows
    R8: Keep kilometer as-is
    """
    start_time = time.time()

    # Define paths using pathlib
    input_path = Path("data/raw/Used_Car_Sales_dataset.csv")
    output_path = Path("data/processed/cleaned_data.parquet")
    report_path = Path("reports/cleaning_report.txt")

    # Ensure output directories exist
    output_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    report_lines = []

    try:
        # Đọc file CSV
        df = pd.read_csv(input_path)
        original_count = len(df)
        print_report("=" * 60, report_lines)
        print_report("DATA CLEANING REPORT", report_lines)
        print_report("=" * 60, report_lines)
        print_report(f"Total rows in original dataset: {original_count}", report_lines)
        print_report("", report_lines)

    except FileNotFoundError:
        print(f"Error: Input file not found at {input_path}")
        sys.exit(1)

    # Rule 1: Filter seller == "privat"
    rows_before = len(df)
    df = df[df["seller"] == "privat"]
    rows_after = len(df)
    rows_removed = rows_before - rows_after
    removed_pct = (rows_removed / original_count) * 100
    print_report("R1: Filter seller == 'privat'", report_lines)
    print_report(f"  Rows before: {rows_before}", report_lines)
    print_report(f"  Rows after: {rows_after}", report_lines)
    print_report(f"  Rows removed: {rows_removed}", report_lines)
    print_report(f"  % removed (vs original): {removed_pct:.2f}%", report_lines)
    print_report("", report_lines)

    # Rule 2: Filter offerType == "Angebot"
    rows_before = len(df)
    df = df[df["offerType"] == "Angebot"]
    rows_after = len(df)
    rows_removed = rows_before - rows_after
    removed_pct = (rows_removed / original_count) * 100
    print_report("R2: Filter offerType == 'Angebot'", report_lines)
    print_report(f"  Rows before: {rows_before}", report_lines)
    print_report(f"  Rows after: {rows_after}", report_lines)
    print_report(f"  Rows removed: {rows_removed}", report_lines)
    print_report(f"  % removed (vs original): {removed_pct:.2f}%", report_lines)
    print_report("", report_lines)

    # Rule 3: Filter 1950 <= yearOfRegistration <= 2016
    rows_before = len(df)
    df = df[(df["yearOfRegistration"] >= 1950) & (df["yearOfRegistration"] <= 2016)]
    rows_after = len(df)
    rows_removed = rows_before - rows_after
    removed_pct = (rows_removed / original_count) * 100
    print_report("R3: Filter 1950 <= yearOfRegistration <= 2016", report_lines)
    print_report(f"  Rows before: {rows_before}", report_lines)
    print_report(f"  Rows after: {rows_after}", report_lines)
    print_report(f"  Rows removed: {rows_removed}", report_lines)
    print_report(f"  % removed (vs original): {removed_pct:.2f}%", report_lines)
    print_report("", report_lines)

    # Rule 4: Filter price != 0
    rows_before = len(df)
    df = df[df["price"] != 0]
    rows_after = len(df)
    rows_removed = rows_before - rows_after
    removed_pct = (rows_removed / original_count) * 100
    print_report("R4: Filter price != 0", report_lines)
    print_report(f"  Rows before: {rows_before}", report_lines)
    print_report(f"  Rows after: {rows_after}", report_lines)
    print_report(f"  Rows removed: {rows_removed}", report_lines)
    print_report(f"  % removed (vs original): {removed_pct:.2f}%", report_lines)
    print_report("", report_lines)

    # Rule 5: Filter price <= 150000
    rows_before = len(df)
    df = df[df["price"] <= 150000]
    rows_after = len(df)
    rows_removed = rows_before - rows_after
    removed_pct = (rows_removed / original_count) * 100
    print_report("R5: Filter price <= 150000", report_lines)
    print_report(f"  Rows before: {rows_before}", report_lines)
    print_report(f"  Rows after: {rows_after}", report_lines)
    print_report(f"  Rows removed: {rows_removed}", report_lines)
    print_report(f"  % removed (vs original): {removed_pct:.2f}%", report_lines)
    print_report("", report_lines)

    # Rule 6: Filter 30 <= powerPS <= 600
    rows_before = len(df)
    df = df[(df["powerPS"] >= 30) & (df["powerPS"] <= 600)]
    rows_after = len(df)
    rows_removed = rows_before - rows_after
    removed_pct = (rows_removed / original_count) * 100
    print_report("R6: Filter 30 <= powerPS <= 600", report_lines)
    print_report(f"  Rows before: {rows_before}", report_lines)
    print_report(f"  Rows after: {rows_after}", report_lines)
    print_report(f"  Rows removed: {rows_removed}", report_lines)
    print_report(f"  % removed (vs original): {removed_pct:.2f}%", report_lines)
    print_report("", report_lines)

    # Rule 7: Convert date columns to datetime and drop NaT rows
    date_columns = ["dateCrawled", "dateCreated", "lastSeen"]
    rows_before = len(df)
    
    # Specify datetime format: m/d/y H:M (e.g., "3/19/16 16:52")
    for col in date_columns:
        df[col] = pd.to_datetime(df[col], format="%m/%d/%y %H:%M", errors="coerce")
    
    # Drop rows where any of the date columns is NaT
    df = df.dropna(subset=date_columns)
    rows_after = len(df)
    rows_removed = rows_before - rows_after
    removed_pct = (rows_removed / original_count) * 100
    print_report("R7: Convert date columns to datetime (drop NaT rows)", report_lines)
    print_report(f"  Rows before: {rows_before}", report_lines)
    print_report(f"  Rows after: {rows_after}", report_lines)
    print_report(f"  Rows removed: {rows_removed}", report_lines)
    print_report(f"  % removed (vs original): {removed_pct:.2f}%", report_lines)
    print_report("", report_lines)

    # Rule 8: Keep kilometer as-is (no action needed)
    print_report("R8: kilometer - giữ nguyên (no action)", report_lines)
    print_report("", report_lines)

    # Save cleaned data to parquet
    try:
        df.to_parquet(output_path, index=False)
        print_report(f"Cleaned data saved to: {output_path}", report_lines)
    except Exception as e:
        print(f"Error saving parquet file: {e}")
        sys.exit(1)

    # Write report to file
    try:
        with open(report_path, "w", encoding="utf-8") as f:
            f.write("\n".join(report_lines))
        print_report(f"\nCleaning report saved to: {report_path}", report_lines)
    except Exception as e:
        print(f"Error saving report file: {e}")
        sys.exit(1)

    # Final summary
    final_count = len(df)
    retention_pct = (final_count / original_count) * 100
    elapsed_time = time.time() - start_time

    print_report("=" * 60, report_lines)
    print_report("TỔNG KẾT", report_lines)
    print_report("=" * 60, report_lines)
    print_report(f"Tổng dòng ban đầu: {original_count}", report_lines)
    print_report(f"Tổng dòng sau clean: {final_count}", report_lines)
    print_report(f"Tổng % dữ liệu giữ lại: {retention_pct:.2f}%", report_lines)
    print_report(f"Thời gian chạy: {elapsed_time:.2f} giây", report_lines)
    print_report("=" * 60, report_lines)


if __name__ == "__main__":
    clean_data()