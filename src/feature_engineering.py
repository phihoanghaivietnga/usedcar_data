"""
Story 2: Feature Engineering Pipeline
Tạo 3 derived fields: car_age, days_listed, price_per_km
"""

import pandas as pd
import numpy as np
from pathlib import Path
import sys


def feature_engineering():
    """
    Tạo 3 trường dữ liệu phái sinh:
    - car_age: 2016 - yearOfRegistration
    - days_listed: (lastSeen - dateCreated).dt.days
    - price_per_km: price / kilometer
    """
    # Define paths using pathlib
    input_path = Path("data/processed/cleaned_data.parquet")
    output_path = Path("data/processed/featured_data.parquet")

    try:
        # Đọc file parquet đã làm sạch
        df = pd.read_parquet(input_path)
        original_shape = df.shape
        print("=" * 60)
        print("FEATURE ENGINEERING REPORT")
        print("=" * 60)
        print(f"Shape ban đầu: {original_shape}")

    except FileNotFoundError:
        print(f"Error: Input file not found at {input_path}")
        sys.exit(1)

    # FIELD 1: car_age = 2016 - yearOfRegistration (int64)
    df["car_age"] = (2016 - df["yearOfRegistration"]).astype("int64")

    # FIELD 2: days_listed = (lastSeen - dateCreated).dt.days (int64)
    # Sau khi tính, drop các dòng có days_listed < 0
    df["days_listed"] = (df["lastSeen"] - df["dateCreated"]).dt.days.astype("int64")
    
    # Ghi nhận số dòng trước khi drop
    rows_before_drop = len(df)
    
    # Drop các dòng có days_listed < 0 (logic error: lastSeen trước dateCreated)
    df = df[df["days_listed"] >= 0]
    rows_after_drop = len(df)
    rows_dropped = rows_before_drop - rows_after_drop

    # FIELD 3: price_per_km = price / kilometer (float64)
    # Nếu kilometer == 0, gán price_per_km = NaN thay vì lỗi chia cho 0
    df["price_per_km"] = np.where(
        df["kilometer"] == 0,
        np.nan,
        (df["price"] / df["kilometer"]).astype("float64")
    )

    # In shape trước và sau khi thêm fields
    final_shape = df.shape
    print(f"Shape sau khi thêm fields: {final_shape}")
    print(f"Số cột thêm mới: {final_shape[1] - original_shape[1]}")

    # In số dòng bị drop do days_listed < 0
    print(f"\nSố dòng bị drop do days_listed < 0: {rows_dropped}")

    # Thống kê nhanh 3 fields mới
    print("\n" + "=" * 60)
    print("THỐNG KÊ 3 FIELD MỚI")
    print("=" * 60)

    print("\ncar_age:")
    print(f"  min: {df['car_age'].min()}")
    print(f"  max: {df['car_age'].max()}")
    print(f"  mean: {df['car_age'].mean():.2f}")

    print("\ndays_listed:")
    print(f"  min: {df['days_listed'].min()}")
    print(f"  max: {df['days_listed'].max()}")
    print(f"  mean: {df['days_listed'].mean():.2f}")

    print("\nprice_per_km (bỏ qua NaN):")
    print(f"  min: {df['price_per_km'].min():.2f}")
    print(f"  max: {df['price_per_km'].max():.2f}")
    print(f"  mean: {df['price_per_km'].mean():.2f}")

    # Save featured data to parquet
    try:
        df.to_parquet(output_path, index=False)
        print(f"\nFeatured data saved to: {output_path}")
    except Exception as e:
        print(f"Error saving parquet file: {e}")
        sys.exit(1)

    print("=" * 60)


if __name__ == "__main__":
    feature_engineering()