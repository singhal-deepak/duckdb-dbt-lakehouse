import duckdb

con = duckdb.connect("dev.duckdb")

print("Schemas:")
print(con.execute("SELECT schema_name FROM information_schema.schemata").fetchdf())

print("\nTables in main_staging:")
print(con.execute("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'main_staging'
""").fetchdf())
