"""
Story 4: Streamlit Dashboard
Used Car Market Analysis Dashboard with 4 tabs:
1. Market Overview
2. Price Lookup
3. Liquidity Ranking
4. Underpriced Alert
"""

import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from pathlib import Path


def load_data():
    """Load featured data from parquet file."""
    data_path = Path("data/processed/featured_data.parquet")
    df = pd.read_parquet(data_path)
    return df


def load_kpi_metrics():
    """Load pre-calculated KPI metrics from JSON file."""
    kpi_path = Path("reports/kpi_metrics.json")
    with open(kpi_path, "r") as f:
        kpi_data = json.load(f)
    return kpi_data


def tab_market_overview(df, kpi_data):
    """TAB 1: Market Overview - Display key metrics and charts."""
    st.header("Market Overview")

    # Get KPI data
    market_overview = kpi_data["kpis"]["market_overview"]
    depreciation_curve = kpi_data["kpis"]["depreciation_curve"]
    brand_share = kpi_data["kpis"]["brand_share"]

    # Display 4 KPI cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Tổng số xe", f"{market_overview['total_cars']:,}")

    with col2:
        st.metric("Giá trung bình", f"€{market_overview['avg_price']:,.0f}")

    with col3:
        st.metric("Giá trung vị", f"€{market_overview['median_price']:,.0f}")

    with col4:
        st.metric("Số km trung bình", f"{market_overview['avg_km']:,.0f} km")

    st.divider()

    # Chart 1: Depreciation Curve
    st.subheader("Average Price by Registration Year")
    depreciation_df = pd.DataFrame(depreciation_curve)
    fig_depreciation = px.line(
        depreciation_df,
        x="year",
        y="avg_price",
        title="Average Price by Registration Year",
        labels={"year": "Năm đăng ký", "avg_price": "Giá trung bình (€)"},
    )
    st.plotly_chart(fig_depreciation, use_container_width=True)

    # Chart 2: Brand Market Share (Top 20)
    st.subheader("Top 20 Brands by Listing Count")
    brand_share_df = pd.DataFrame(brand_share).head(20)
    fig_brand_share = px.bar(
        brand_share_df,
        x="count",
        y="brand",
        orientation="h",
        title="Top 20 Brands by Listing Count",
        labels={"count": "Số lượng đăng", "brand": "Thương hiệu"},
    )
    fig_brand_share.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_brand_share, use_container_width=True)


def tab_price_lookup(df, kpi_data):
    """TAB 2: Price Lookup - Filter by brand, model, year and view prices."""
    st.header("Price Lookup")

    # Sidebar filters
    st.sidebar.header("Bộ lọc")

    # Brand filter
    brands = sorted(df["brand"].unique().tolist())
    selected_brand = st.sidebar.selectbox("Thương hiệu", ["Tất cả"] + brands)

    # Filter dataframe based on brand selection
    if selected_brand != "Tất cả":
        brand_df = df[df["brand"] == selected_brand]
    else:
        brand_df = df

    # Model filter (dynamic based on brand selection)
    models = sorted(brand_df["model"].dropna().unique().tolist())
    selected_model = st.sidebar.selectbox("Dòng xe", ["Tất cả"] + models)

    # Year range slider
    year_min = int(df["yearOfRegistration"].min())
    year_max = int(df["yearOfRegistration"].max())
    year_range = st.sidebar.slider(
        "Năm đăng ký",
        min_value=year_min,
        max_value=year_max,
        value=(year_min, year_max),
    )

    # Apply all filters
    filtered_df = df.copy()
    if selected_brand != "Tất cả":
        filtered_df = filtered_df[filtered_df["brand"] == selected_brand]
    if selected_model != "Tất cả":
        filtered_df = filtered_df[filtered_df["model"] == selected_model]
    filtered_df = filtered_df[
        (filtered_df["yearOfRegistration"] >= year_range[0])
        & (filtered_df["yearOfRegistration"] <= year_range[1])
    ]
    filtered_df = filtered_df[filtered_df["price"] >= 500]

    # Display price metrics
    st.subheader("Thống kê Giá")

    if len(filtered_df) > 0:
        min_price = filtered_df["price"].min()
        avg_price = filtered_df["price"].mean()
        max_price = filtered_df["price"].max()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Giá thấp nhất", f"€{min_price:,.0f}")

        with col2:
            st.metric("Giá trung bình", f"€{avg_price:,.0f}")

        with col3:
            st.metric("Giá cao nhất", f"€{max_price:,.0f}")

        st.write(f"Số xe thỏa mãn: {len(filtered_df):,}")

        # Histogram of prices
        st.subheader("Phân phối Giá")
        fig_hist = px.histogram(
            filtered_df,
            x="price",
            title="Histogram của Giá xe",
            labels={"price": "Giá (€)"},
            nbins=50,
        )
        st.plotly_chart(fig_hist, use_container_width=True)

        # Top 20 cheapest listings
        st.subheader("Top 20 xe rẻ nhất")
        cheapest_df = filtered_df.nsmallest(20, "price")[["brand", "model",
                                                          "yearOfRegistration",
                                                          "kilometer", "price",
                                                          "powerPS", "gearbox"]]

        # Rename columns for display
        display_df = cheapest_df.copy()
        display_df.columns = ["Thương hiệu", "Dòng xe", "Năm", "Số km", "Giá",
                              "Công suất (PS)", "Hộp số"]

        st.dataframe(display_df, use_container_width=True, hide_index=True)
    else:
        st.warning("Không có xe nào thỏa mãn bộ lọc.")


def tab_liquidity_ranking(df, kpi_data):
    """TAB 3: Liquidity Ranking - Show fastest selling models."""
    st.header("Liquidity Ranking")

    liquidity_data = kpi_data["kpis"]["liquidity_speed"]
    liquidity_df = pd.DataFrame(liquidity_data)

    # Create rank column
    liquidity_df["Rank"] = range(1, len(liquidity_df) + 1)

    # Rename columns
    liquidity_df = liquidity_df.rename(columns={
        "brand": "Thương hiệu",
        "model": "Dòng xe",
        "avg_days": "Số ngày trung bình",
        "count": "Tổng số đăng"
    })

    # Reorder columns
    liquidity_df = liquidity_df[["Rank", "Thương hiệu", "Dòng xe",
                                 "Số ngày trung bình", "Tổng số đăng"]]

    # Display table
    st.subheader("Bảng Xếp hạng Tốc độ Bán")
    st.write("Được sắp xếp theo số ngày trung bình tăng dần (nhanh nhất lên đầu)")

    # Create styled table with highlight for first row
    def highlight_first(s):
        return ["font-weight: bold; background-color: #d5f5e3;" if i == 0 else ""
                for i in range(len(s))]

    styled_df = liquidity_df.style.apply(highlight_first)

    st.dataframe(styled_df, use_container_width=True, hide_index=True)

    st.divider()

    # Chart: Fastest Selling Models
    st.subheader("Fastest Selling Models (avg days on market)")
    top_20_liquidity = liquidity_df.head(20).copy()
    top_20_liquidity["Model Key"] = (top_20_liquidity["Thương hiệu"].astype(str) + " - " +
                                      top_20_liquidity["Dòng xe"].astype(str))

    fig_liquidity = px.bar(
        top_20_liquidity,
        x="Số ngày trung bình",
        y="Model Key",
        orientation="h",
        title="Fastest Selling Models (Top 20 - avg days on market)",
        labels={"Số ngày trung bình": "Số ngày trung bình", "Model Key": "Thương hiệu - Dòng xe"},
    )
    fig_liquidity.update_layout(yaxis={"categoryorder": "total descending"})
    st.plotly_chart(fig_liquidity, use_container_width=True)


def tab_underpriced_alert(df, kpi_data):
    """TAB 4: Underpriced Alert - Show vehicles below 25th percentile price."""
    st.header("Underpriced Alert")

    st.write("""
    Danh sách các xe đang bán dưới giá trị thị trường (25th percentile) cho dòng xe đó.
    Điều kiện lọc:
    - Năm đăng ký >= 2003
    - Không đâm đụng (notRepairedDamage = 'nein')
    - Số km < 150,000
    - Giá < Phân vị 25% (25th percentile) của dòng xe
    """)

    # Filter conditions
    filtered_df = df[
        (df["yearOfRegistration"] >= 2003)
        & (df["notRepairedDamage"] == "nein")
        & (df["kilometer"] < 150000)
        & (df["price"] >= 500)
    ].copy()

    if len(filtered_df) == 0:
        st.warning("Không có xe nào thỏa mãn điều kiện lọc.")
        return

    # Calculate 25th percentile by model
    percentile_25 = filtered_df.groupby("model")["price"].quantile(0.25).reset_index()
    percentile_25.columns = ["model", "p25_price"]

    # Merge with filtered dataframe
    merged_df = pd.merge(filtered_df, percentile_25, on="model", how="left")

    # Filter where price < 25th percentile
    underpriced_df = merged_df[merged_df["price"] < merged_df["p25_price"]].copy()

    if len(underpriced_df) == 0:
        st.info("Không có xe nào đang bán dưới mức giá 25th percentile.")
        return

    # Calculate discount percentage
    underpriced_df["discount_pct"] = ((underpriced_df["p25_price"] - underpriced_df["price"])
                                      / underpriced_df["p25_price"] * 100)

    # Select columns for display
    display_df = underpriced_df[["brand", "model", "yearOfRegistration",
                                 "kilometer", "price", "p25_price",
                                 "discount_pct"]].copy()

    # Rename columns
    display_df.columns = ["Thương hiệu", "Dòng xe", "Năm", "Số km",
                          "Giá hiện tại", "Giá 25th percentile", "Giảm giá (%)"]

    # Sort by discount percentage descending (largest discount first)
    display_df = display_df.sort_values("Giảm giá (%)", ascending=False)

    st.write(f"Tìm thấy {len(display_df):,} xe đang bán dưới giá trị thị trường.")

    # Display table with formatting
    st.dataframe(display_df, use_container_width=True, hide_index=True)

    # Download button
    csv = display_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Tải về CSV",
        csv,
        "underpriced_alert.csv",
        "text/csv",
        key="download-csv",
    )


def main():
    """Main function to run the Streamlit dashboard."""
    st.set_page_config(
        page_title="Used Car Market Dashboard",
        page_icon="🚗",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Load data
    with st.spinner("Đang tải dữ liệu..."):
        df = load_data()
        kpi_data = load_kpi_metrics()

    # Sidebar navigation
    st.sidebar.title("Navigation")
    tabs = ["Market Overview", "Price Lookup", "Liquidity Ranking", "Underpriced Alert"]
    selected_tab = st.sidebar.radio("Chọn tab", tabs)

    # Display selected tab
    if selected_tab == "Market Overview":
        tab_market_overview(df, kpi_data)
    elif selected_tab == "Price Lookup":
        tab_price_lookup(df, kpi_data)
    elif selected_tab == "Liquidity Ranking":
        tab_liquidity_ranking(df, kpi_data)
    elif selected_tab == "Underpriced Alert":
        tab_underpriced_alert(df, kpi_data)


if __name__ == "__main__":
    main()