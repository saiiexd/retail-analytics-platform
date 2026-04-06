from fastapi import FastAPI
from sqlalchemy import create_engine
import pandas as pd
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(title="Retail Analytics API", description="API for retail analytics data")

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}")

engine = create_engine(DATABASE_URL)


# ---------------- ROOT ----------------
@app.get("/")
def home():
    """Root endpoint returning API status."""
    return {"message": "Retail Analytics API Running"}


# ---------------- KPI ----------------
@app.get("/kpi")
def get_kpis():
    """Get key performance indicators: total revenue, orders, and customers."""
    query = """
    SELECT
        SUM(sales) AS revenue,
        COUNT(DISTINCT invoice) AS orders,
        COUNT(DISTINCT customer_id) AS customers
    FROM retail_transactions;
    """
    df = pd.read_sql(query, engine)

    return {
        "total_revenue": float(df["revenue"][0]),
        "total_orders": int(df["orders"][0]),
        "total_customers": int(df["customers"][0])
    }


# ---------------- MONTHLY REVENUE ----------------
@app.get("/monthly-revenue")
def monthly_revenue():
    """Get monthly revenue trends."""
    query = """
    SELECT
        DATE_TRUNC('month', invoicedate::timestamp) AS month,
        SUM(sales) AS revenue
    FROM retail_transactions
    GROUP BY DATE_TRUNC('month', invoicedate::timestamp)
    ORDER BY month;
    """
    df = pd.read_sql(query, engine)

    return df.to_dict(orient="records")


# ---------------- TOP PRODUCTS ----------------
@app.get("/top-products")
def top_products():
    """Get top 10 products by revenue."""
    query = """
    SELECT
        description,
        SUM(sales) AS revenue
    FROM retail_transactions
    GROUP BY description
    ORDER BY revenue DESC
    LIMIT 10;
    """
    df = pd.read_sql(query, engine)

    return df.to_dict(orient="records")