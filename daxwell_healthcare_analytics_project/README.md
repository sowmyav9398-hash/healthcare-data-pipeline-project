# End-to-End Healthcare Data Pipeline & KPI Dashboard

## Overview
This solo project demonstrates an end-to-end Data Analyst workflow using SQL, Python, Pandas, PySpark, ETL design, data validation, KPI reporting, and dashboard-ready outputs.

## Business Problem
Healthcare operations teams need reliable reporting to monitor patient visits, revenue, cost, length of stay, readmission rate, and satisfaction. This project automates data cleaning, validation, transformation, and KPI generation.

## Tech Stack
- SQL
- Python
- Pandas
- NumPy
- PySpark
- Power BI-ready CSV outputs
- Git/GitHub

## Project Structure
```text
data/raw/healthcare_operations_raw.csv
data/processed/
scripts/etl_pipeline.py
scripts/pyspark_etl_pipeline.py
sql/analytics_queries.sql
notebooks/healthcare_eda_walkthrough.py
dashboards/powerbi_dashboard_instructions.md
docs/video_walkthrough_script.md
```

## How to Run
```bash
pip install -r requirements.txt
python scripts/etl_pipeline.py
```

## KPI Framework
- Patient Visit Count
- Total Revenue
- Total Cost
- Average Length of Stay
- Readmission Rate
- Average Satisfaction Score
- Margin Rate
- High Cost Case Flag

## Data Quality Checks
- Missing Patient IDs
- Duplicate Visit IDs
- Negative Revenue
- Invalid Length of Stay
- Invalid Admit/Discharge Dates

## Business Impact
- Improves reporting accuracy
- Reduces manual reporting effort
- Standardizes KPI definitions
- Provides dashboard-ready outputs
- Identifies anomalies for operational review