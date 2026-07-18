import streamlit as st
import plotly.express as px

from utils import load_cleaned_data

st.set_page_config(
    page_title="SQL Analytics",
    page_icon="🗄️",
    layout="wide"
)

st.title("🗄️ SQL Business Analytics")

st.markdown("---")

df = load_cleaned_data()

st.subheader("📊 Key Business Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Revenue", f"£{df['TotalPrice'].sum():,.2f}")

with col2:
    st.metric("Customers", df["CustomerID"].nunique())

with col3:
    st.metric("Products", df["Description"].nunique())

with col4:
    st.metric("Orders", df["InvoiceNo"].nunique())

st.markdown("---")
st.subheader("🌍 Revenue by Country")

country = (
    df.groupby("Country")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    country,
    x="Country",
    y="TotalPrice",
    text_auto=".2s",
    title="Top 10 Countries by Revenue"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("🏆 Top 10 Customers")

customers = (
    df.groupby("CustomerID")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    customers,
    x="CustomerID",
    y="TotalPrice",
    title="Highest Spending Customers"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("📦 Top 10 Selling Products")

products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    products,
    x="Description",
    y="Quantity",
    title="Top Selling Products"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("💰 Top Revenue Products")

revenue = (
    df.groupby("Description")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    revenue,
    x="Description",
    y="TotalPrice",
    title="Highest Revenue Products"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("📅 Monthly Revenue")

monthly = df.copy()

monthly["Month"] = monthly["InvoiceDate"].dt.to_period("M").astype(str)

monthly = (
    monthly.groupby("Month")["TotalPrice"]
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

st.subheader("📄 SQL Queries Used")

with st.expander("View SQL Queries"):

    st.code("""
SELECT COUNT(*) FROM online_retail;

SELECT COUNT(DISTINCT CustomerID)
FROM online_retail;

SELECT Country,
SUM(TotalPrice)
FROM online_retail
GROUP BY Country;

SELECT Description,
SUM(Quantity)
FROM online_retail
GROUP BY Description
ORDER BY SUM(Quantity) DESC;

SELECT CustomerID,
SUM(TotalPrice)
FROM online_retail
GROUP BY CustomerID
ORDER BY SUM(TotalPrice) DESC;
""", language="sql")

