# dbt + DuckDB Lakehouse Project

## Architecture
Parquet (Storage) → DuckDB (Compute) → dbt (Transform)

## Layers
- src: raw file ingestion
- stg: cleaned + standardized
- marts: business metrics

## How to Run

```bash
pip install -r requirements.txt
dbt run
dbt test
