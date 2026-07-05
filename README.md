# Retail Data Warehouse ETL Pipeline

A mini data warehouse project built with pure Python, pandas, SQL, and SQLite. It models a retail/e-commerce analytics workflow using Olist-style source data, transforms raw CSV files into a simple star schema, validates data quality, and runs business analysis queries.

## Architecture

```text
CSV Files (Raw Layer)
        |
        v
Python ETL Scripts
        |
        v
Data Quality Checks
        |
        v
SQLite Data Warehouse
        |
        v
Analytics Queries
        |
        v
Reports
```

## Tech Stack

- Python
- pandas
- sqlite3
- SQL
- pytest

## Project Structure

```text
retail-data-warehouse-etl-pipeline/
  data/
    raw/
    processed/
  etl/
    extract.py
    transform.py
    load.py
  warehouse/
    retail_dw.sqlite
  sql/
    create_tables.sql
    revenue_analysis.sql
    customer_metrics.sql
    seller_performance.sql
  tests/
    test_quality.py
  docs/
    architecture.md
    schema.md
  main.py
  requirements.txt
```

## Warehouse Schema

The pipeline creates a simple star schema:

- `dim_customer`
- `dim_product`
- `dim_date`
- `dim_seller`
- `fact_orders`

## Quick Start

1. Create and activate a virtual environment.

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Run the ETL pipeline.

```bash
python main.py
```

4. Run tests.

```bash
pytest
```

The repository includes small sample CSV files in `data/raw/`, so the project runs immediately. To use the full Brazilian E-Commerce Public Dataset by Olist, download the CSV files from Kaggle and replace the sample files in `data/raw/` with the matching Olist files.

## Analytics Included

- Monthly revenue
- Top selling products
- Customer order metrics
- Seller performance

## Future Cloud Implementation

| Current | Production Equivalent |
| --- | --- |
| CSV | ADLS / S3 |
| pandas | PySpark |
| SQLite | Delta Lake / Cloud Data Warehouse |
| `python main.py` | Airflow / Cron |
| SQL files | dbt models |

