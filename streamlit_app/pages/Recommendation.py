import streamlit as st
import pandas as pd
import plotly.express as px

from utils import (
    load_cleaned_data,
    recommend_products
)

st.set_page_config(
    page_title="Product Recommendation",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ Product Recommendation System")

st.markdown("---")

df = load_cleaned_data()

st.subheader("Select a Product")

products = sorted(df["Description"].dropna().unique())

selected_product = st.selectbox(
    "Choose Product",
    products
)

if st.button("Recommend Products"):

    recommendations = recommend_products(selected_product)

    if recommendations:

        st.success(
            f"Top {len(recommendations)} Recommended Products"
        )

        recommendation_df = pd.DataFrame(
            {
                "Recommended Products": recommendations
            }
        )

        st.dataframe(
            recommendation_df,
            use_container_width=True
        )

    else:

        st.error("No recommendations found.")

st.markdown("---")

st.subheader("Top 20 Most Purchased Products")

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(20)
    .reset_index()
)

fig = px.bar(
    top_products,
    x="Description",
    y="Quantity",
    title="Most Purchased Products"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Top 20 Highest Revenue Products")

revenue_products = (
    df.groupby("Description")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
    .head(20)
    .reset_index()
)

fig = px.bar(
    revenue_products,
    x="Description",
    y="TotalPrice",
    title="Highest Revenue Products"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Top Products by Revenue (Pie Chart)")

fig = px.pie(
    revenue_products,
    names="Description",
    values="TotalPrice",
    title="Revenue Share of Top Products"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

st.info("""
### How the Recommendation System Works

This recommendation engine uses **Item-Based Collaborative Filtering**.

It analyzes customers' purchase history and calculates **Cosine Similarity** between products.

When a product is selected, the system recommends the most similar products based on purchasing patterns.
""")

