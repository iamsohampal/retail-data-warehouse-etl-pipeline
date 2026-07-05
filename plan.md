Ah, yes, that changes the target a lot. If the goal is **GitHub profile optics + easy AI-assisted development + no environment headache**, then I would *not* make him build a real Spark/Kafka/Databricks project locally.

A lot of fresher “data engineering projects” accidentally become DevOps projects because suddenly you need Java, Spark configs, Docker, credentials, cloud setup, etc. Not worth it for a first repo.

I’d suggest this:

**Project: Mini Data Warehouse + ETL Pipeline in Pure Python**

Repo name:
`retail-data-warehouse-etl-pipeline`

Tech:

* Python only
* pandas
* sqlite3 (built into Python)
* SQL
* pytest
* optional Streamlit dashboard

No Java. No servers. No cloud.

Dataset:
Use the classic **Brazilian E-Commerce Public Dataset by Olist**.

It has:

* customers
* orders
* payments
* products
* sellers
* reviews
* geolocation

It naturally looks like enterprise data.

Architecture:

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
Reports / Dashboard
```

Repo structure:

```text
retail-data-warehouse-etl-pipeline/

data/
 ├── raw/
 ├── processed/

etl/
 ├── extract.py
 ├── transform.py
 ├── load.py

warehouse/
 └── retail_dw.sqlite

sql/
 ├── create_tables.sql
 ├── revenue_analysis.sql
 ├── customer_metrics.sql

tests/
 └── test_quality.py

docs/
 ├── architecture.png
 └── schema.md

README.md
requirements.txt
main.py
```

Features to claim:

✅ Built ETL pipeline
✅ Created star schema
✅ Implemented data validation
✅ Automated data loading
✅ Generated business insights

Implement:

`dim_customer`

```text
customer_id
location
```

`dim_product`

```text
product_id
category
```

`dim_date`

```text
date_id
day
month
year
```

`fact_orders`

```text
order_id
customer_id
product_id
sales_amount
quantity
date_id
```

Then SQL queries:

* top selling products
* monthly revenue
* customer retention
* seller performance

Why this is better for him:

* Claude/Codex can create 90% of it correctly
* runs with `python main.py`
* GitHub shows actual code
* no dependency hell
* directly connected to DE concepts from ILP

If he wants to sprinkle his training keywords, add a section:

“Future Cloud Implementation”

```text
Current        Production Equivalent

CSV        ->  ADLS/S3
Pandas     ->  PySpark
SQLite     ->  Delta Lake
Cron       ->  Airflow
SQL        ->  dbt
```

That makes it clear he understands the bigger ecosystem without pretending he deployed a fake enterprise platform.

This is the one I’d make first. It can genuinely be finished in an evening with AI tools but still look like a proper data engineering repo.
