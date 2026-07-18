import streamlit as st
import pandas as pd
import plotly.express as px

from utils import load_cleaned_data

# ----------------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------------

st.set_page_config(
    page_title="EDA",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Exploratory Data Analysis")

st.markdown("---")

# ----------------------------------------------------------
# LOAD DATA
# ----------------------------------------------------------

df = load_cleaned_data()

# ----------------------------------------------------------
# SIDEBAR
# ----------------------------------------------------------

st.sidebar.header("EDA Filters")

countries = sorted(df["Country"].unique())

selected_country = st.sidebar.multiselect(
    "Select Country",
    countries,
    default=countries
)

filtered_df = df[df["Country"].isin(selected_country)]

# ----------------------------------------------------------
# DATA PREVIEW
# ----------------------------------------------------------

st.subheader("Dataset Preview")

st.dataframe(filtered_df.head(20), use_container_width=True)

# ----------------------------------------------------------
# DATASET INFORMATION
# ----------------------------------------------------------

st.subheader("Dataset Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Rows", filtered_df.shape[0])

with col2:
    st.metric("Columns", filtered_df.shape[1])

with col3:
    st.metric("Countries", filtered_df["Country"].nunique())

st.markdown("---")

# ----------------------------------------------------------
# QUANTITY DISTRIBUTION
# ----------------------------------------------------------

fig = px.histogram(
    filtered_df,
    x="Quantity",
    nbins=50,
    title="Quantity Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# UNIT PRICE DISTRIBUTION
# ----------------------------------------------------------

fig = px.histogram(
    filtered_df,
    x="UnitPrice",
    nbins=50,
    title="Unit Price Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# TOTAL PURCHASE DISTRIBUTION
# ----------------------------------------------------------

fig = px.histogram(
    filtered_df,
    x="TotalPrice",
    nbins=50,
    title="Total Purchase Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# TOP PRODUCTS
# ----------------------------------------------------------

top_products = (
    filtered_df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(15)
    .reset_index()
)

fig = px.bar(
    top_products,
    x="Description",
    y="Quantity",
    title="Top Selling Products"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# TOP CUSTOMERS
# ----------------------------------------------------------

top_customers = (
    filtered_df.groupby("CustomerID")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
    .head(15)
    .reset_index()
)

fig = px.bar(
    top_customers,
    x="CustomerID",
    y="TotalPrice",
    title="Top Customers"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# COUNTRY SALES
# ----------------------------------------------------------

country_sales = (
    filtered_df.groupby("Country")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
    .head(15)
    .reset_index()
)

fig = px.bar(
    country_sales,
    x="Country",
    y="TotalPrice",
    title="Revenue by Country"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# COUNTRY PIE
# ----------------------------------------------------------

fig = px.pie(
    country_sales,
    values="TotalPrice",
    names="Country",
    title="Country-wise Revenue"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# MONTHLY SALES
# ----------------------------------------------------------

filtered_df["Month"] = (
    pd.to_datetime(filtered_df["InvoiceDate"])
    .dt.to_period("M")
    .astype(str)
)

monthly_sales = (
    filtered_df.groupby("Month")["TotalPrice"]
    .sum()
    .reset_index()
)

fig = px.line(
    monthly_sales,
    x="Month",
    y="TotalPrice",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# CORRELATION HEATMAP
# ----------------------------------------------------------

corr = filtered_df[
    ["Quantity", "UnitPrice", "TotalPrice"]
].corr()

fig = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale="RdBu_r",
    title="Correlation Heatmap"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# BOXPLOTS
# ----------------------------------------------------------

fig = px.box(
    filtered_df,
    y="Quantity",
    title="Quantity Boxplot"
)

st.plotly_chart(fig, use_container_width=True)

fig = px.box(
    filtered_df,
    y="UnitPrice",
    title="Unit Price Boxplot"
)

st.plotly_chart(fig, use_container_width=True)

fig = px.box(
    filtered_df,
    y="TotalPrice",
    title="Total Purchase Boxplot"
)

st.plotly_chart(fig, use_container_width=True)

