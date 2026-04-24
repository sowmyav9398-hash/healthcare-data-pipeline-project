import pandas as pd
import numpy as np
from pathlib import Path

RAW_FILE = Path("data/raw/healthcare_operations_raw.csv")
OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)

def validate(df):
    return pd.DataFrame([
        {"check_name":"missing_patient_id","issue_count":int(df["patient_id"].isna().sum()),"severity":"high"},
        {"check_name":"duplicate_visit_id","issue_count":int(df["visit_id"].duplicated().sum()),"severity":"high"},
        {"check_name":"negative_revenue","issue_count":int((df["revenue"] < 0).sum()),"severity":"high"},
        {"check_name":"invalid_length_of_stay","issue_count":int((df["length_of_stay"] <= 0).sum()),"severity":"medium"},
        {"check_name":"discharge_before_admit","issue_count":int((df["discharge_date"] < df["admit_date"]).sum()),"severity":"high"}
    ])

def main():
    raw = pd.read_csv(RAW_FILE, parse_dates=["admit_date","discharge_date"])
    validate(raw).to_csv(OUT/"data_quality_report_before.csv", index=False)

    clean = raw.dropna(subset=["patient_id","visit_id"]).drop_duplicates(subset=["visit_id"])
    clean = clean[(clean["revenue"] >= 0) & (clean["length_of_stay"] > 0) & (clean["discharge_date"] >= clean["admit_date"])].copy()

    clean["admit_month"] = clean["admit_date"].dt.to_period("M").astype(str)
    clean["margin"] = clean["revenue"] - clean["cost"]
    clean["margin_rate"] = np.where(clean["revenue"] > 0, clean["margin"] / clean["revenue"], 0)
    clean["cost_per_day"] = clean["cost"] / clean["length_of_stay"]
    clean["high_cost_case_flag"] = (clean["cost"] > clean["cost"].quantile(.90)).astype(int)

    validate(clean).to_csv(OUT/"data_quality_report_after.csv", index=False)
    clean.to_csv(OUT/"healthcare_operations_clean.csv", index=False)

    kpi = clean.groupby(["admit_month","department"], as_index=False).agg(
        patient_visits=("visit_id","nunique"),
        total_revenue=("revenue","sum"),
        total_cost=("cost","sum"),
        avg_length_of_stay=("length_of_stay","mean"),
        readmission_rate=("readmission_flag","mean"),
        avg_satisfaction=("patient_satisfaction_score","mean"),
        avg_margin_rate=("margin_rate","mean")
    )
    kpi["readmission_rate"] = (kpi["readmission_rate"]*100).round(2)
    kpi["avg_margin_rate"] = (kpi["avg_margin_rate"]*100).round(2)
    kpi["avg_length_of_stay"] = kpi["avg_length_of_stay"].round(2)
    kpi["avg_satisfaction"] = kpi["avg_satisfaction"].round(2)
    kpi.to_csv(OUT/"monthly_department_kpi_summary.csv", index=False)

    anomaly = clean[(clean["high_cost_case_flag"] == 1) | (clean["patient_satisfaction_score"] < 60) | (clean["readmission_flag"] == 1)]
    anomaly.to_csv(OUT/"anomaly_review_report.csv", index=False)

    print("ETL completed")
    print("Raw rows:", len(raw))
    print("Clean rows:", len(clean))

if __name__ == "__main__":
    main()