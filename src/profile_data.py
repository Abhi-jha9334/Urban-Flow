import duckdb

con = duckdb.connect("data/urbanflow.duckdb")

con.sql("""
    SELECT
        COUNT(*) FILTER (WHERE trip_distance <= 0) AS bad_distance,
        COUNT(*) FILTER (WHERE fare_amount <= 0) AS bad_fare,
        COUNT(*) FILTER (WHERE tpep_dropoff_datetime <= tpep_pickup_datetime) AS bad_time,
        COUNT(*) FILTER (WHERE passenger_count IS NULL) AS null_passengers,
        COUNT(*) FILTER (WHERE tpep_pickup_datetime < '2025-01-01'
                            OR tpep_pickup_datetime >= '2025-02-01') AS wrong_month
    FROM bronze_trips
""").show(max_width=200)

con.close()