import streamlit as st
import pandas as pd
import plotly.express as px

from utils import (
    load_cleaned_data,
    total_customers,
    total_orders,
    total_products,
    total_revenue
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Business Dashboard")

st.markdown("---")

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = load_cleaned_data()

# --------------------------------------------------
# SIDEBAR FILTER
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

countries = sorted(df["Country"].unique())

selected_country = st.sidebar.multiselect(
    "Select Country",
    countries,
    default=countries
)

filtered_df = df[df["Country"].isin(selected_country)]

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "💰 Total Revenue",
        f"£{total_revenue(filtered_df):,.2f}"
    )

with col2:
    st.metric(
        "👥 Customers",
        total_customers(filtered_df)
    )

with col3:
    st.metric(
        "📦 Products",
        total_products(filtered_df)
    )

with col4:
    st.metric(
        "🧾 Orders",
        total_orders(filtered_df)
    )

st.markdown("---")

# --------------------------------------------------
# TOP 10 COUNTRIES
# --------------------------------------------------

country_sales = (
    filtered_df
    .groupby("Country")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    country_sales,
    x="Country",
    y="TotalPrice",
    title="Top 10 Countries by Revenue",
    text_auto=".2s"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# TOP PRODUCTS
# --------------------------------------------------

top_products = (
    filtered_df
    .groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    top_products,
    x="Description",
    y="Quantity",
    title="Top Selling Products"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# MONTHLY SALES
# --------------------------------------------------

filtered_df["Month"] = (
    pd.to_datetime(filtered_df["InvoiceDate"])
    .dt.to_period("M")
    .astype(str)
)

monthly = (
    filtered_df
    .groupby("Month")["TotalPrice"]
    .sum()
    .reset_index()
)

fig = px.line(
    monthly,
    x="Month",
    y="TotalPrice",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# COUNTRY PIE CHART
# --------------------------------------------------

country = (
    filtered_df
    .groupby("Country")["TotalPrice"]
    .sum()
    .nlargest(10)
    .reset_index()
)

fig = px.pie(
    country,
    values="TotalPrice",
    names="Country",
    title="Revenue Share by Country"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# DATA TABLE
# --------------------------------------------------

st.subheader("Dataset Preview")

st.dataframe(
    filtered_df.head(20),
    use_container_width=True
)

# --------------------------------------------------
# DOWNLOAD BUTTON
# --------------------------------------------------

csv = filtered_df.to_csv(index=False)

st.download_button(
    "⬇ Download Filtered Dataset",
    csv,
    "filtered_dataset.csv",
    "text/csv"
)