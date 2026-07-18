import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

st.title("ℹ️ About Shopper Spectrum")

st.markdown("---")

st.header("📌 Project Overview")

st.write("""
**Shopper Spectrum** is an end-to-end Customer Analytics project developed using
Machine Learning, SQL and Streamlit.

The objective of this project is to analyze customer purchasing behaviour,
identify valuable customer segments and recommend products based on purchase history.

The project demonstrates the complete data analytics workflow from
raw data to deployment.
""")

st.markdown("---")

st.header("🎯 Objectives")

st.markdown("""
- Perform Data Cleaning
- Perform Exploratory Data Analysis
- Build Customer Segmentation using RFM Analysis
- Develop K-Means Clustering Model
- Build Product Recommendation System
- Perform SQL Business Analytics
- Develop Interactive Dashboard using Streamlit
""")

st.markdown("---")

st.header("📂 Dataset Information")

st.markdown("""
**Dataset Name**

Online Retail Dataset

**Source**

UCI Machine Learning Repository

**Domain**

E-Commerce

**Attributes**

- InvoiceNo
- StockCode
- Description
- Quantity
- InvoiceDate
- UnitPrice
- CustomerID
- Country

The dataset contains online retail transactions from a UK-based online retailer.
""")

st.markdown("---")

st.header("🤖 Machine Learning Models")

st.markdown("""
### Customer Segmentation

- RFM Analysis
- Feature Scaling
- K-Means Clustering
- Silhouette Score Evaluation

### Product Recommendation

- Item-Based Collaborative Filtering
- Cosine Similarity
""")

st.markdown("---")

st.header("🗄 SQL Analytics")

st.markdown("""
Business insights generated include:

- Total Revenue
- Customer Analysis
- Product Analysis
- Country Analysis
- Monthly Revenue
- Top Customers
- Top Products
""")

st.markdown("---")

st.header("🛠 Technologies Used")

col1, col2 = st.columns(2)

with col1:

    st.success("""
Python

Pandas

NumPy

Scikit-Learn

Streamlit

Plotly
""")

with col2:

    st.success("""
MySQL

SQLAlchemy

Joblib

GitHub

Jupyter Notebook
""")

st.markdown("---")

st.header("📊 Project Workflow")

st.markdown("""
1. Data Collection

2. Data Cleaning

3. Exploratory Data Analysis

4. Feature Engineering

5. Customer Segmentation

6. Product Recommendation

7. SQL Analytics

8. Dashboard Development

9. Deployment
""")

st.markdown("---")

st.header("👨‍💻 Developer")

st.write("""
**Name**

Vasimalla Suraj

MBA – Business Analytics

Amity University Hyderabad

Email:
surajvasimalla55@gmail.com

LinkedIn:
https://www.linkedin.com/in/suraj-vasimalla-1b3592258/
""")

st.markdown("---")

st.success("✅ Shopper Spectrum Successfully Developed using Machine Learning, SQL and Streamlit.")