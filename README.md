# 🚕 UrbanFlow: End-to-End Data Engineering & Analytics Platform

Turning 3.4M+ raw NYC Yellow Taxi trips (January 2025) into a tested data model and an interactive Power BI dashboard.

![Dashboard](dashboard.png)

## Architecture
Parquet source → Bronze (raw) → Silver (cleaned) → Gold (star schema) → Quality checks → Power BI

## Tech Stack
Python · SQL · DuckDB · Parquet · Power BI · DAX

## What This Project Covers

| Role | Work done |
|---|---|
| Data Engineering | Python ingestion, medallion pipeline, Parquet exports |
| Analytics Engineering | SQL transformations, star schema, data quality checks |
| Data Analysis | DAX measures, KPI dashboard, business insights |

## Data Model
- **Fact:** `fact_trips`
- **Dimensions:** `dim_date`, `dim_zone`, `dim_payment`

## Data Quality
- 3,475,226 raw rows → 3,252,492 clean rows (6.4% removed)
- Removed: non-positive distance or fare, invalid trip times, out-of-month records
- Missing passenger counts kept, to avoid losing 15% of the raw data
- 5/5 checks passed: row count, fares, zone keys, payment keys, unique zones

## Key Insights
- **$88M** total revenue, **$18.22** average fare, **15.14 min** average trip
- Demand peaks around **6 PM**; **Thursday** is the busiest day
- **JFK** and **LaGuardia** airports lead pickup zones by revenue
- **74.5%** of trips are paid by credit card
- Card riders tip **22.94%** of the fare on average

## How to Run
    pip install -r requirements.txt
    python src/download.py
    python src/bronze.py
    python src/silver.py
    python src/gold.py
    python src/checks.py
    python src/export.py

## Author
**Abhishek Jha**