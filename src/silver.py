import duckdb

con = duckdb.connect("data/urbanflow.duckdb")

con.execute("""
    CREATE OR REPLACE TABLE silver_trips AS
    SELECT *,
        date_diff('minute', tpep_pickup_datetime, tpep_dropoff_datetime) AS trip_minutes
    FROM bronze_trips
    WHERE trip_distance > 0
      AND fare_amount > 0
      AND tpep_dropoff_datetime > tpep_pickup_datetime
      AND tpep_pickup_datetime >= '2025-01-01'
      AND tpep_pickup_datetime < '2025-02-01'
""")

con.sql("""
    SELECT
        (SELECT COUNT(*) FROM bronze_trips) AS bronze_rows,
        (SELECT COUNT(*) FROM silver_trips) AS silver_rows
""").show()

con.close()