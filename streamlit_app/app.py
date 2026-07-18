import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main-title{
    text-align:center;
    color:#1565C0;
    font-size:42px;
    font-weight:bold;
}

.sub-title{
    text-align:center;
    color:gray;
    font-size:20px;
}

.card{
    background-color:#F8F9FA;
    padding:20px;
    border-radius:10px;
    border:1px solid #DDDDDD;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.markdown(
    "<h1 class='main-title'>🛒 Shopper Spectrum</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='sub-title'>Customer Segmentation & Product Recommendation System</p>",
    unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------

st.header("📌 Project Overview")

st.write("""
Shopper Spectrum is an end-to-end Machine Learning project developed
to analyze customer purchasing behaviour using an Online Retail dataset.

The application performs:

• Customer Segmentation using RFM Analysis & K-Means Clustering

• Product Recommendation using Item-Based Collaborative Filtering

• Interactive Exploratory Data Analysis (EDA)

• SQL Business Analytics

• Dashboard with KPIs and Visualizations

""")

# --------------------------------------------------
# TECHNOLOGIES
# --------------------------------------------------

st.header("🛠 Technologies Used")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("""
Python

Pandas

NumPy

Scikit-Learn
""")

with col2:
    st.success("""
MySQL

Streamlit

Joblib

Plotly
""")

with col3:
    st.success("""
Matplotlib

Seaborn

KMeans

Cosine Similarity
""")

st.divider()

# --------------------------------------------------
# PROJECT WORKFLOW
# --------------------------------------------------

st.header("📊 Project Workflow")

st.markdown("""
1. Data Collection

2. Data Cleaning

3. Exploratory Data Analysis

4. Feature Engineering (RFM)

5. Customer Segmentation

6. Product Recommendation

7. SQL Analytics

8. Interactive Dashboard
""")

st.divider()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("📂 Navigation")

st.sidebar.success(
"""
Use the Pages section above to navigate.

Dashboard

EDA

Customer Segment

Recommendation

SQL Analytics

About
"""
)

st.sidebar.info(
"""
Developed using Streamlit
"""
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption("Shopper Spectrum | Business Analytics & Machine Learning Project")