import pandas as pd
import joblib
from pathlib import Path

# ======================================================
# BASE PATH
# ======================================================

BASE_PATH = Path(__file__).resolve().parent.parent

# ======================================================
# DATASET PATHS
# ======================================================

CLEANED_DATA = BASE_PATH / "dataset" / "cleaned_online_retail.csv"

RFM_DATA = BASE_PATH / "dataset" / "rfm_customer_segments.csv"

# ======================================================
# MODEL PATHS
# ======================================================

KMEANS_MODEL = BASE_PATH / "models" / "kmeans_model.pkl"

SCALER_MODEL = BASE_PATH / "models" / "scaler.pkl"

SIMILARITY_MODEL = BASE_PATH / "models" / "item_similarity.pkl"

# ======================================================
# Load Datasets
# ======================================================

def load_cleaned_data():

    try:

        df = pd.read_csv(CLEANED_DATA)

        df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

        return df

    except FileNotFoundError:

        raise FileNotFoundError(
            f"""
Dataset not found.

Expected Location:

{CLEANED_DATA}

Please make sure cleaned_online_retail.csv exists inside the dataset folder.
"""
        )

    except Exception as e:

        raise Exception(
            f"Error while loading cleaned dataset:\n{e}"
        )


def load_rfm_data():

    try:

        return pd.read_csv(RFM_DATA)

    except FileNotFoundError:

        raise FileNotFoundError(
            f"""
RFM dataset not found.

Expected Location:

{RFM_DATA}

Please save rfm_customer_segments.csv inside dataset folder.
"""
        )

    except Exception as e:

        raise Exception(
            f"Error loading RFM dataset:\n{e}"
        )

# ======================================================
# Load Models
# ======================================================

def load_kmeans():

    try:

        return joblib.load(KMEANS_MODEL)

    except FileNotFoundError:

        raise FileNotFoundError(
            f"""
KMeans model not found.

Expected Location:

{KMEANS_MODEL}
"""
        )

    except Exception as e:

        raise Exception(
            f"Error loading KMeans model:\n{e}"
        )


def load_scaler():

    try:

        return joblib.load(SCALER_MODEL)

    except FileNotFoundError:

        raise FileNotFoundError(
            f"""
Scaler model not found.

Expected Location:

{SCALER_MODEL}
"""
        )

    except Exception as e:

        raise Exception(
            f"Error loading scaler model:\n{e}"
        )


def load_similarity():

    try:

        return joblib.load(SIMILARITY_MODEL)

    except FileNotFoundError:

        raise FileNotFoundError(
            f"""
Similarity model not found.

Expected Location:

{SIMILARITY_MODEL}
"""
        )

    except Exception as e:

        raise Exception(
            f"Error loading similarity model:\n{e}"
        )

# ======================================================
# Customer Prediction
# ======================================================

def predict_customer_segment(recency,
                             frequency,
                             monetary):

    scaler = load_scaler()

    model = load_kmeans()

    values = scaler.transform([
        [
            recency,
            frequency,
            monetary
        ]
    ])

    prediction = model.predict(values)[0]

    labels = {

        0: "Regular Customers",

        1: "At-Risk Customers",

        2: "High-Value Customers",

        3: "Loyal Customers"

    }

    return labels[prediction]

# ======================================================
# Product Recommendation
# ======================================================

def recommend_products(product_name,
                       top_n=5):

    similarity = load_similarity()

    product_name = product_name.strip()

    if product_name not in similarity.index:

        return []

    recommendations = (

        similarity[product_name]

        .sort_values(ascending=False)

        .iloc[1:top_n+1]

        .index

        .tolist()

    )

    return recommendations

# ======================================================
# KPI Functions
# ======================================================

def total_revenue(df):

    return round(df["TotalPrice"].sum(),2)


def total_customers(df):

    return df["CustomerID"].nunique()


def total_products(df):

    return df["Description"].nunique()


def total_orders(df):

    return df["InvoiceNo"].nunique()