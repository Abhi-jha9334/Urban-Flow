from pathlib import Path
import requests

URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet"
OUT = Path("data/raw/yellow_2025_01.parquet")

print("Download shuru...")
OUT.parent.mkdir(parents=True, exist_ok=True)
r = requests.get(URL, timeout=300)
r.raise_for_status()
OUT.write_bytes(r.content)
print(f"Saved {OUT.stat().st_size / 1e6:.1f} MB")
