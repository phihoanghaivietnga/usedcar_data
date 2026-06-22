#!/usr/bin/env python3
"""
Story 3: EDA Insights - Tính toán 10 KPI từ dữ liệu xe cũ

Input:  data/processed/featured_data.parquet
Output: reports/kpi_metrics.json
"""

import pandas as pd
import numpy as np
import json
from pathlib import Path
from datetime import datetime, timezone


def round_float(value):
    """Làm tròn giá trị float về 2 chữ số thập phân"""
    if pd.isna(value):
        return None
    return round(float(value), 2)


def calculate_kpi1_market_overview(df):
    """
    KPI 1 - Market Overview:
    - total_cars: count(rows)
    - avg_price: mean(price)
    - median_price: median(price)
    - avg_km: mean(kilometer)
    """
    total_cars = len(df)
    avg_price = df['price'].mean()
    median_price = df['price'].median()
    avg_km = df['kilometer'].mean()
    
    result = {
        "total_cars": int(total_cars),
        "avg_price": round_float(avg_price),
        "median_price": round_float(median_price),
        "avg_km": round_float(avg_km)
    }
    
    print(f"KPI1 done: {total_cars} records")
    return result


def calculate_kpi2_depreciation_curve(df):
    """
    KPI 2 - Depreciation Curve:
    Group by yearOfRegistration, tính mean(price).
    Sort theo yearOfRegistration tăng dần.
    """
    depreciation = df.groupby('yearOfRegistration')['price'].mean().reset_index()
    depreciation.columns = ['year', 'avg_price']
    depreciation = depreciation.sort_values('year').to_dict('records')
    
    # Make sure all values are rounded
    for item in depreciation:
        item['year'] = int(item['year'])
        item['avg_price'] = round_float(item['avg_price'])
    
    print(f"KPI2 done: {len(depreciation)} years")
    return depreciation


def calculate_kpi3_brand_share(df):
    """
    KPI 3 - Brand Share:
    Group by brand, tính count và % trên tổng.
    Sort theo count giảm dần, lấy top 20.
    """
    total = len(df)
    brand_counts = df['brand'].value_counts().reset_index()
    brand_counts.columns = ['brand', 'count']
    
    # Calculate percentage
    brand_counts['pct'] = (brand_counts['count'] / total * 100).round(2)
    
    # Sort by count descending, take top 20
    brand_share = brand_counts.head(20).to_dict('records')
    
    print(f"KPI3 done: {len(brand_share)} brands")
    return brand_share


def calculate_kpi3b_top_models(df):
    """
    KPI 3b - Top Models:
    Group by model, tính count.
    Sort theo count giảm dần, lấy top 20.
    """
    model_counts = df['model'].value_counts().reset_index()
    model_counts.columns = ['model', 'count']
    
    top_models = model_counts.head(20).to_dict('records')
    
    print(f"KPI3b done: {len(top_models)} models")
    return top_models


def calculate_kpi4_gearbox_premium(df):
    """
    KPI 4 - Gearbox Premium:
    - Group by yearOfRegistration + gearbox, tính mean(price)
    - Chỉ lấy "manuell" và "automatik", bỏ qua NaN gearbox
    - Tính premium% = (avg_automatik - avg_manuell) / avg_manuell * 100
      cho toàn dataset (không split theo năm)
    """
    # Filter valid gearbox values
    valid_gearbox = df[df['gearbox'].isin(['manuell', 'automatik'])].copy()
    
    # Calculate overall averages
    manuell_avg = valid_gearbox[valid_gearbox['gearbox'] == 'manuell']['price'].mean()
    automatik_avg = valid_gearbox[valid_gearbox['gearbox'] == 'automatik']['price'].mean()
    
    premium_pct = ((automatik_avg - manuell_avg) / manuell_avg * 100) if manuell_avg > 0 else 0
    
    # Calculate by year
    by_year_data = valid_gearbox.groupby(['yearOfRegistration', 'gearbox'])['price'].mean().unstack(fill_value=0)
    by_year_data = by_year_data.reset_index()
    
    by_year = []
    for _, row in by_year_data.iterrows():
        year = int(row['yearOfRegistration'])
        manuell_val = row.get('manuell', 0)
        automatik_val = row.get('automatik', 0)
        
        if manuell_val > 0:
            by_year.append({
                "year": year,
                "manuell": round_float(manuell_val),
                "automatik": round_float(automatik_val)
            })
    
    result = {
        "avg_price_manuell": round_float(manuell_avg),
        "avg_price_automatik": round_float(automatik_avg),
        "premium_pct": round_float(premium_pct),
        "by_year": by_year
    }
    
    print(f"KPI4 done: {len(by_year)} years with gearbox data")
    return result


def calculate_kpi5_damage_penalty(df):
    """
    KPI 5 - Damage Penalty:
    - Chỉ dùng dòng notRepairedDamage IN ["ja", "nein"], bỏ NaN
    - avg_price_no_damage: mean(price) where nein
    - avg_price_damaged: mean(price) where ja
    - penalty_pct: (damaged - no_damage) / no_damage * 100
    """
    valid_damage = df[df['notRepairedDamage'].isin(['ja', 'nein'])].copy()
    
    no_damage_avg = valid_damage[valid_damage['notRepairedDamage'] == 'nein']['price'].mean()
    damaged_avg = valid_damage[valid_damage['notRepairedDamage'] == 'ja']['price'].mean()
    
    penalty_pct = ((damaged_avg - no_damage_avg) / no_damage_avg * 100) if no_damage_avg > 0 else 0
    
    result = {
        "avg_price_no_damage": round_float(no_damage_avg),
        "avg_price_damaged": round_float(damaged_avg),
        "penalty_pct": round_float(penalty_pct)
    }
    
    print(f"KPI5 done: damage data processed")
    return result


def calculate_kpi6_liquidity_speed(df):
    """
    KPI 6 - Liquidity Speed:
    - Group by brand + model, tính mean(days_listed) và count
    - Chỉ giữ nhóm có count >= 50 (tránh kết luận từ mẫu nhỏ)
    - Sort theo mean(days_listed) tăng dần, lấy top 20
    """
    liquidity = df.groupby(['brand', 'model']).agg(
        avg_days=('days_listed', 'mean'),
        count=('days_listed', 'count')
    ).reset_index()
    
    # Filter by count >= 200
    liquidity = liquidity[liquidity['count'] >= 200]
    
    # Sort by avg_days ascending, take top 20
    liquidity = liquidity.sort_values('avg_days').head(20)
    
    result = []
    for _, row in liquidity.iterrows():
        result.append({
            "brand": row['brand'],
            "model": row['model'],
            "avg_days": round_float(row['avg_days']),
            "count": int(row['count'])
        })
    
    print(f"KPI6 done: {len(result)} brands/models with count >= 200")
    return result


def calculate_kpi7_odo_impact(df):
    """
    KPI 7 - ODO Impact:
    - Group by kilometer bucket, tính mean(price) và count
    - Sort theo kilometer tăng dần
    """
    # Group by kilometer (already binned to discrete values)
    odo_impact = df.groupby('kilometer').agg(
        avg_price=('price', 'mean'),
        count=('price', 'count')
    ).reset_index()
    
    # Sort by kilometer ascending
    odo_impact = odo_impact.sort_values('kilometer')
    
    result = []
    for _, row in odo_impact.iterrows():
        result.append({
            "km": int(row['kilometer']),
            "avg_price": round_float(row['avg_price']),
            "count": int(row['count'])
        })
    
    print(f"KPI7 done: {len(result)} kilometer buckets")
    return result


def calculate_kpi8_power_price(df):
    """
    KPI 8 - Power & Price:
    - correlation: corr(powerPS, price)
    - popular_range: top 5 powerPS bins (bin size = 50 PS)
    - by_power_bin: [{"bin_label":"50-100 PS", "avg_price":..., "count":...}, ...]
    """
    # Calculate correlation
    correlation = df['powerPS'].corr(df['price'])
    
    # Create power bins (bin size = 50 PS)
    power_bins = pd.cut(df['powerPS'], bins=range(0, 1000, 50), right=False)
    df['power_bin'] = power_bins
    
    power_price = df.groupby('power_bin').agg(
        avg_price=('price', 'mean'),
        count=('price', 'count')
    ).reset_index()
    
    # Sort by count descending for popular range
    power_price_sorted = power_price.sort_values('count', ascending=False)
    popular_range = power_price_sorted.head(5).to_dict('records')
    
    # Create by_power_bin sorted by power ascending
    power_price_sorted_by_power = power_price.sort_values('power_bin')
    by_power_bin = []
    for _, row in power_price_sorted_by_power.iterrows():
        bin_label = str(row['power_bin'])
        by_power_bin.append({
            "bin_label": bin_label,
            "avg_price": round_float(row['avg_price']),
            "count": int(row['count'])
        })
    
    result = {
        "correlation": round_float(correlation),
        "popular_range": [
            {"bin_label": str(x['power_bin']), "count": int(x['count'])}
            for x in popular_range
        ],
        "by_power_bin": by_power_bin
    }
    
    print(f"KPI8 done: correlation = {round_float(correlation)}")
    return result


def calculate_kpi9_geo_hotspots(df):
    """
    KPI 9 - Geo Hotspots:
    - Làm tròn Lattitude và Longitude đến 1 chữ số thập phân
    - Group by (lat_round, lon_round), tính count và mean(price)
    - Chỉ giữ cluster có count >= 100
    - Sort theo count giảm dần, lấy top 30
    """
    # Round lat/lon to 1 decimal place
    df_geo = df.copy()
    df_geo['lat_round'] = df_geo['Lattitude'].round(1)
    df_geo['lon_round'] = df_geo['Longitude'].round(1)
    
    geo_hotspots = df_geo.groupby(['lat_round', 'lon_round']).agg(
        count=('lat_round', 'count'),
        avg_price=('price', 'mean')
    ).reset_index()
    
    # Filter by count >= 100
    geo_hotspots = geo_hotspots[geo_hotspots['count'] >= 100]
    
    # Sort by count descending, take top 30
    geo_hotspots = geo_hotspots.sort_values('count', ascending=False).head(30)
    
    result = []
    for _, row in geo_hotspots.iterrows():
        result.append({
            "lat": round_float(row['lat_round']),
            "lon": round_float(row['lon_round']),
            "count": int(row['count']),
            "avg_price": round_float(row['avg_price'])
        })
    
    print(f"KPI9 done: {len(result)} geo hotspots")
    return result


def calculate_kpi10_underpriced_alerts(df):
    """
    KPI 10 - Underpriced Alerts:
    - Tính p25 của price theo từng model
    - Filter dòng thỏa TẤT CẢ 4 điều kiện:
      1. yearOfRegistration >= 2003
      2. notRepairedDamage == "nein"
      3. kilometer <= 125000
      4. price < p25 của model tương ứng
    - Lấy tối đa 200 dòng đầu, sort theo price tăng dần
    - Các cột cần giữ: brand, model, yearOfRegistration, kilometer,
      price, powerPS, gearbox, vehicleType, days_listed, postalCode
    """
    # Calculate p25 by model
    p25_by_model = df.groupby('model')['price'].quantile(0.25)
    
    # Filter based on 4 conditions
    filtered = df[
        (df['yearOfRegistration'] >= 2003) &
        (df['notRepairedDamage'] == 'nein') &
        (df['kilometer'] <= 125000)
    ].copy()

    # Remove suspicious low prices (spam/placeholder listings)
    filtered = filtered[filtered['price'] >= 500]
    
    # Add p25 value for each row
    filtered['p25_price'] = filtered['model'].map(p25_by_model)
    
    # Filter rows where price < p25
    underpriced = filtered[filtered['price'] < filtered['p25_price']].copy()
    
    # Sort by price ascending, take top 200
    underpriced = underpriced.sort_values('price').head(200)
    
    # Select required columns
    columns_to_keep = [
        'brand', 'model', 'yearOfRegistration', 'kilometer',
        'price', 'powerPS', 'gearbox', 'vehicleType',
        'days_listed', 'postalCode'
    ]
    
    result = []
    for _, row in underpriced.iterrows():
        result.append({
            "brand": row['brand'],
            "model": row['model'],
            "yearOfRegistration": int(row['yearOfRegistration']),
            "kilometer": int(row['kilometer']),
            "price": int(row['price']),
            "powerPS": int(row['powerPS']),
            "gearbox": row['gearbox'],
            "vehicleType": row['vehicleType'],
            "days_listed": int(row['days_listed']),
            "postalCode": int(row['postalCode'])
        })
    
    print(f"KPI10 done: {len(result)} underpriced alerts")
    return result


def main():
    """Main function to calculate all KPIs and save to JSON"""
    
    # Define paths
    input_path = Path('data/processed/featured_data.parquet')
    output_path = Path('reports/kpi_metrics.json')
    
    # Read input data
    try:
        df = pd.read_parquet(input_path)
    except FileNotFoundError:
        print(f"Error: Input file not found: {input_path}")
        sys.exit(1)
    
    total_records = len(df)
    print(f"Loaded {total_records} records from {input_path}")
    
    # Calculate all KPIs
    kpis = {
        "market_overview": calculate_kpi1_market_overview(df),
        "depreciation_curve": calculate_kpi2_depreciation_curve(df),
        "brand_share": calculate_kpi3_brand_share(df),
        "top_models": calculate_kpi3b_top_models(df),
        "gearbox_premium": calculate_kpi4_gearbox_premium(df),
        "damage_penalty": calculate_kpi5_damage_penalty(df),
        "liquidity_speed": calculate_kpi6_liquidity_speed(df),
        "odo_impact": calculate_kpi7_odo_impact(df),
        "power_price": calculate_kpi8_power_price(df),
        "geo_hotspots": calculate_kpi9_geo_hotspots(df),
        "underpriced_alerts": calculate_kpi10_underpriced_alerts(df)
    }
    
    # Build output structure
    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_records_used": total_records,
        "kpis": kpis
    }
    
    # Write to JSON file
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)
        print(f"\nOutput saved to {output_path}")
    except Exception as e:
        print(f"Error writing output file: {e}")
        sys.exit(1)


if __name__ == "__main__":
    import sys
    main()