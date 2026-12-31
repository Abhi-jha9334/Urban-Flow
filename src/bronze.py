import duckdb

con = duckdb.connect("data/urbanflow.duckdb")

con.execute("""
    CREATE OR REPLACE TABLE bronze_trips AS
    SELECT * FROM 'data/raw/yellow_2025_01.parquet'
""")

print(con.sql("SELECT COUNT(*) AS total_rows FROM bronze_trips"))
print(con.sql("SELECT * FROM bronze_trips LIMIT 5"))

con.close()