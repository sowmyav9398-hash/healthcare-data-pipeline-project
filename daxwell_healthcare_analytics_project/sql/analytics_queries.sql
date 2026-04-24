-- Data quality checks
SELECT
  SUM(CASE WHEN patient_id IS NULL THEN 1 ELSE 0 END) AS missing_patient_id_count,
  SUM(CASE WHEN revenue < 0 THEN 1 ELSE 0 END) AS negative_revenue_count,
  SUM(CASE WHEN length_of_stay <= 0 THEN 1 ELSE 0 END) AS invalid_los_count
FROM healthcare_operations_raw;

-- Duplicate validation
SELECT visit_id, COUNT(*) AS duplicate_count
FROM healthcare_operations_raw
GROUP BY visit_id
HAVING COUNT(*) > 1;

-- KPI framework
SELECT
  DATE_TRUNC('month', admit_date) AS admit_month,
  department,
  COUNT(DISTINCT visit_id) AS patient_visits,
  SUM(revenue) AS total_revenue,
  SUM(cost) AS total_cost,
  AVG(length_of_stay) AS avg_length_of_stay,
  AVG(readmission_flag) * 100 AS readmission_rate,
  AVG(patient_satisfaction_score) AS avg_satisfaction
FROM healthcare_operations_clean
GROUP BY DATE_TRUNC('month', admit_date), department
ORDER BY admit_month, department;

-- Operational anomaly review
SELECT *
FROM healthcare_operations_clean
WHERE readmission_flag = 1
   OR patient_satisfaction_score < 60
   OR high_cost_case_flag = 1;