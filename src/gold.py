from pathlib import Path
import duckdb
import requests

url = "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv"
r = requests.get(url, timeout=60)
r.raise_for_status()
Path("data/raw/zones.csv").write_bytes(r.content)

con = duckdb.connect("data/urbanflow.duckdb")

con.execute("""
    CREATE OR REPLACE TABLE dim_zone AS
    SELECT * FROM 'data/raw/zones.csv';

    CREATE OR REPLACE TABLE dim_payment AS
    SELECT * FROM (VALUES
        (0,'Flex Fare'), (1,'Credit Card'), (2,'Cash'), (3,'No Charge'),
        (4,'Dispute'), (5,'Unknown'), (6,'Voided')
    ) AS t(payment_type, payment_name);

    CREATE OR REPLACE TABLE dim_date AS
    SELECT DISTINCT
        CAST(tpep_pickup_datetime AS DATE) AS date_key,
        dayname(tpep_pickup_datetime) AS day_name,
        isodow(tpep_pickup_datetime) AS day_no
    FROM silver_trips;

    CREATE OR REPLACE TABLE fact_trips AS
    SELECT
        CAST(tpep_pickup_datetime AS DATE) AS date_key,
        hour(tpep_pickup_datetime) AS pickup_hour,
        PULocationID AS pickup_zone_id,
        DOLocationID AS dropoff_zone_id,
        payment_type,
        trip_distance, trip_minutes, fare_amount, tip_amount, total_amount
    FROM silver_trips;
""")

for t in ["dim_zone", "dim_payment", "dim_date", "fact_trips"]:
    print(t, con.sql(f"SELECT COUNT(*) FROM {t}").fetchall()[0][0])

con.close()