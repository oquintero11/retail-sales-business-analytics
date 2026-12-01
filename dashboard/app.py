
import streamlit as st
import pandas as pd
from pathlib import Path

# Configure dashboard
st.set_page_config(
    page_title="Retail Sales Analytics",
    page_icon="📊",
    layout="wide"
)

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load dataset
csv_path = project_folder / "data" / "superstore_cleaned.csv"
df = pd.read_csv(csv_path)

# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Dashboard title
st.title("Retail Sales & Business Performance Dashboard")

st.markdown(
    "An interactive analysis of sales, profitability, "
    "customer behavior, and business performance."
)

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_category = st.sidebar.multiselect(
    "Select Product Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

# Filter dataset
filtered_df = df[
    (df["Region"].isin(selected_region)) &
    (df["Category"].isin(selected_category))
]

# Calculate key business metrics
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()

profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales > 0 else 0
)

# Display key metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Profit Margin", f"{profit_margin:.2f}%")

st.divider()

st.subheader("Dataset Preview")

st.dataframe(filtered_df.head(10), use_container_width=True)

# Sales by Product Category
st.divider()

st.subheader("Sales by Product Category")

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(category_sales)
# Monthly Sales Trends
st.divider()

st.subheader("Monthly Sales Trends")

monthly_sales = (
    filtered_df.assign(
        Month=filtered_df["Order Date"].dt.to_period("M").astype(str)
    )
    .groupby("Month")["Sales"]
    .sum()
)

st.line_chart(monthly_sales)
# Profit by Region
st.divider()

st.subheader("Profit by Region")

regional_profit = (
    filtered_df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(regional_profit)
