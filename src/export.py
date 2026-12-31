from pathlib import Path
import duckdb

Path("data/powerbi").mkdir(parents=True, exist_ok=True)
con = duckdb.connect("data/urbanflow.duckdb")

for t in ["fact_trips", "dim_zone", "dim_payment", "dim_date"]:
    con.execute(f"COPY {t} TO 'data/powerbi/{t}.parquet' (FORMAT parquet)")
    print("Exported", t)

con.close()