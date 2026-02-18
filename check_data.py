import duckdb

con = duckdb.connect("dev.duckdb")

print("\nData from stg_customers:\n")
print(
    con.execute("""
        SELECT *
        FROM dev.main_marts.customer_metrics
    """).fetchdf()
)
# objects present in dev.main_staging.stg_customers
# dev.main_marts.customer_metrics   (if configured)

