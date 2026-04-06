import streamlit as st
import requests
import pandas as pd
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API base URL from environment or default
BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="Retail Analytics Dashboard", layout="wide")

st.title("Retail Analytics Dashboard")

st.markdown("Dashboard for visualizing retail analytics data from the API.")


# ---------------- KPI ----------------
st.header("Key Performance Indicators")

try:
    kpi = requests.get(f"{BASE_URL}/kpi").json()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"£{kpi['total_revenue']:,.2f}")
    col2.metric("Total Orders", f"{kpi['total_orders']:,}")
    col3.metric("Total Customers", f"{kpi['total_customers']:,}")
except Exception as e:
    st.error(f"Error loading KPIs: {e}")


# ---------------- MONTHLY TREND ----------------
st.header("Monthly Revenue Trend")

try:
    monthly = requests.get(f"{BASE_URL}/monthly-revenue").json()
    monthly_df = pd.DataFrame(monthly)

    monthly_df["month"] = pd.to_datetime(monthly_df["month"])

    st.line_chart(monthly_df.set_index("month")["revenue"])
except Exception as e:
    st.error(f"Error loading monthly revenue: {e}")


# ---------------- TOP PRODUCTS ----------------
st.header("Top 10 Products by Revenue")

try:
    products = requests.get(f"{BASE_URL}/top-products").json()
    products_df = pd.DataFrame(products)

    st.bar_chart(products_df.set_index("description")["revenue"])
except Exception as e:
    st.error(f"Error loading top products: {e}")