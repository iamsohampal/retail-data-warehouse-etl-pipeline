from pathlib import Path

from etl.extract import extract_raw_data
from etl.load import initialize_warehouse, load_warehouse, run_query_file
from etl.transform import transform_to_star_schema


BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
WAREHOUSE_PATH = BASE_DIR / "warehouse" / "retail_dw.sqlite"
SQL_DIR = BASE_DIR / "sql"


def main() -> None:
    print("Starting retail data warehouse ETL pipeline...")

    raw_data = extract_raw_data(RAW_DIR)
    warehouse_tables = transform_to_star_schema(raw_data)

    initialize_warehouse(WAREHOUSE_PATH, SQL_DIR / "create_tables.sql")
    load_warehouse(WAREHOUSE_PATH, warehouse_tables)

    print(f"Warehouse created at: {WAREHOUSE_PATH}")
    print("\nMonthly revenue:")
    print(run_query_file(WAREHOUSE_PATH, SQL_DIR / "revenue_analysis.sql").to_string(index=False))

    print("\nCustomer metrics:")
    print(run_query_file(WAREHOUSE_PATH, SQL_DIR / "customer_metrics.sql").to_string(index=False))


if __name__ == "__main__":
    main()

