import duckdb

con = duckdb.connect("data/urbanflow.duckdb")

# Har query "kharab rows" ginti hai, 0 aana chahiye
checks = {
    "row_count_match": "SELECT ABS((SELECT COUNT(*) FROM silver_trips) - (SELECT COUNT(*) FROM fact_trips))",
    "no_bad_fare": "SELECT COUNT(*) FROM fact_trips WHERE fare_amount <= 0",
    "valid_pickup_zone": "SELECT COUNT(*) FROM fact_trips WHERE pickup_zone_id NOT IN (SELECT LocationID FROM dim_zone)",
    "valid_payment": "SELECT COUNT(*) FROM fact_trips WHERE payment_type NOT IN (SELECT payment_type FROM dim_payment)",
    "unique_zone_id": "SELECT COUNT(*) - COUNT(DISTINCT LocationID) FROM dim_zone",
}

failed = 0
for name, query in checks.items():
    bad = con.sql(query).fetchall()[0][0]
    print("PASS" if bad == 0 else "FAIL", name, bad)
    failed += bad != 0

print(f"{len(checks) - failed}/{len(checks)} checks passed")
con.close()