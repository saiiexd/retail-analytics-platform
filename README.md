# End-to-End Retail Analytics Platform

## Overview

This project implements a comprehensive end-to-end retail analytics platform that processes raw transaction data, stores it in a PostgreSQL database, performs advanced analytics including customer segmentation and time-series forecasting, and provides interactive visualizations through a web dashboard. The system solves the challenge of extracting actionable business insights from large-scale retail transaction data, enabling data-driven decision making for revenue optimization and customer relationship management.

## Architecture

The platform follows a modern data pipeline architecture:

```
Raw Data → Data Processing → PostgreSQL Database → FastAPI Backend → Streamlit Dashboard
```

- **Data Ingestion**: Automated loading and cleaning of retail transaction data
- **Data Storage**: Relational database for efficient querying and analytics
- **API Layer**: RESTful endpoints for data access and business logic
- **Visualization**: Interactive dashboard for business users

## Features

- **Data Pipeline**: Automated ETL process with data validation and cleaning
- **SQL Analytics**: Complex queries for KPIs, trends, and business metrics
- **RFM Segmentation**: Customer segmentation based on Recency, Frequency, and Monetary value
- **Time-Series Forecasting**: Revenue prediction using Facebook Prophet
- **REST API**: FastAPI-based backend with structured endpoints
- **Interactive Dashboard**: Streamlit-powered visualization interface

## Tech Stack

- **Programming Language**: Python 3.8+
- **Data Processing**: pandas, NumPy
- **Database**: PostgreSQL with SQLAlchemy
- **API Framework**: FastAPI with Uvicorn
- **Visualization**: Streamlit, Matplotlib, Seaborn
- **Forecasting**: Facebook Prophet
- **Environment Management**: python-dotenv

## Project Structure

```
retail-analytics-platform/
│
├── data/
│   ├── raw/                 # Raw transaction data
│   └── processed/           # Cleaned and processed data
│
├── notebooks/
│   └── retail_pipeline.ipynb # Complete data pipeline notebook
│
├── src/
│   ├── api/
│   │   └── app.py           # FastAPI application
│   ├── processing/          # Data processing modules
│   └── utils/               # Utility functions
│
├── dashboard/
│   └── app.py               # Streamlit dashboard
│
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
└── README.md               # Project documentation
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- PostgreSQL database
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/retail-analytics-platform.git
cd retail-analytics-platform
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup PostgreSQL Database

Create a PostgreSQL database named `retail_db` and update the connection details in `.env`:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=retail_db
DB_USER=your_username
DB_PASSWORD=your_password
```

### 5. Run the Data Pipeline

Execute the notebook `notebooks/retail_pipeline.ipynb` to process data and load it into the database.

### 6. Start the API Server

```bash
uvicorn src.api.app:app --reload
```

The API will be available at `http://127.0.0.1:8000`

### 7. Launch the Dashboard

```bash
streamlit run dashboard/app.py
```

Access the dashboard at `http://localhost:8501`

## API Endpoints

- `GET /` - API health check
- `GET /kpi` - Key performance indicators (revenue, orders, customers)
- `GET /monthly-revenue` - Monthly revenue trends
- `GET /top-products` - Top 10 products by revenue

## Screenshots

*[Dashboard screenshots would be placed here]*

## Results / Insights

### Customer Segmentation Insights

The RFM analysis reveals distinct customer segments:
- **Best Customers**: High recency, frequency, and monetary scores
- **Loyal Customers**: Recent and frequent purchasers
- **At Risk**: Low engagement customers requiring re-engagement strategies

### Revenue Trends

Monthly revenue analysis shows seasonal patterns and growth trends, enabling better inventory and staffing decisions.

### Forecasting Value

Time-series forecasting provides 30-day revenue predictions with confidence intervals, supporting financial planning and resource allocation.

## Resume Value

This project demonstrates expertise in:
- End-to-end data engineering pipelines
- Database design and optimization
- API development with modern frameworks
- Data visualization and business intelligence
- Machine learning for business forecasting
- Production-quality code with proper error handling and configuration management

Perfect for data engineering, backend development, or analytics engineering roles.