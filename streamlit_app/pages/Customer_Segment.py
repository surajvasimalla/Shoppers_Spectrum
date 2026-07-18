import streamlit as st
import pandas as pd
import plotly.express as px

from utils import (
    load_rfm_data,
    predict_customer_segment
)

# ----------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------

st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="👥",
    layout="wide"
)

st.title("👥 Customer Segmentation")

st.markdown("---")

# ----------------------------------------------------
# LOAD DATA
# ----------------------------------------------------

rfm = load_rfm_data()

# ----------------------------------------------------
# SEGMENT SUMMARY
# ----------------------------------------------------

st.subheader("Customer Segment Distribution")

segment_count = (
    rfm["Segment"]
    .value_counts()
    .reset_index()
)

segment_count.columns = ["Segment", "Customers"]

fig = px.bar(
    segment_count,
    x="Segment",
    y="Customers",
    color="Segment",
    title="Customers in Each Segment"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------
# SEGMENT REVENUE
# ----------------------------------------------------

segment_revenue = (
    rfm.groupby("Segment")["Monetary"]
    .sum()
    .reset_index()
)

fig = px.pie(
    segment_revenue,
    names="Segment",
    values="Monetary",
    title="Revenue Contribution by Segment"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------
# SEGMENT TABLE
# ----------------------------------------------------

st.subheader("Customer Segment Dataset")

st.dataframe(
    rfm.head(30),
    use_container_width=True
)

st.markdown("---")

st.header("Predict Customer Segment")

col1, col2, col3 = st.columns(3)

with col1:

    recency = st.number_input(
        "Recency (Days)",
        min_value=0,
        value=30
    )

with col2:

    frequency = st.number_input(
        "Frequency",
        min_value=1,
        value=5
    )

with col3:

    monetary = st.number_input(
        "Monetary (£)",
        min_value=0.0,
        value=1000.0
    )

if st.button("Predict Customer Segment"):

    segment = predict_customer_segment(
        recency,
        frequency,
        monetary
    )

    st.success(f"Predicted Segment : {segment}")

st.markdown("---")

st.subheader("Business Interpretation")

st.info("""
🟢 High-Value Customers

• Purchase frequently

• Spend the most

• Recent customers

• VIP customers


🟡 Loyal Customers

• Good purchase frequency

• High spending

• Repeat buyers


🔵 Regular Customers

• Moderate spending

• Moderate frequency

• Growth potential


🔴 At-Risk Customers

• Long time since last purchase

• Low spending

• Low purchase frequency

• Need retention campaigns

""")

