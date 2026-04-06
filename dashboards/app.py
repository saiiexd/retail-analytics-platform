import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# DB connection
engine = create_engine("postgresql://postgres:<your-password>@localhost:5432/retail_db")

st.title("Retail Analytics Dashboard")

# KPI Section
query_kpi = """
SELECT 
    SUM(sales) AS revenue,
    COUNT(DISTINCT invoice) AS orders,
    COUNT(DISTINCT customer_id) AS customers
FROM retail_transactions;
"""

kpi_df = pd.read_sql(query_kpi, engine)

st.metric("Total Revenue", round(kpi_df['revenue'][0], 2))
st.metric("Total Orders", kpi_df['orders'][0])
st.metric("Total Customers", kpi_df['customers'][0])

# Monthly Trend
query_trend = """
SELECT 
    DATE_TRUNC('month', invoicedate::timestamp) AS month,
    SUM(sales) AS revenue
FROM retail_transactions
GROUP BY DATE_TRUNC('month', invoicedate::timestamp)
ORDER BY month;
"""

trend_df = pd.read_sql(query_trend, engine)

st.line_chart(trend_df.set_index('month'))

# Top Products
query_products = """
SELECT 
    description,
    SUM(sales) AS revenue
FROM retail_transactions
GROUP BY description
ORDER BY revenue DESC
LIMIT 10;
"""

products_df = pd.read_sql(query_products, engine)

st.bar_chart(products_df.set_index('description'))