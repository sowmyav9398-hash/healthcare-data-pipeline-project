# 5–10 Minute Video Walkthrough Script

Hi, my name is Sowmya. I will walk through my solo project, an end-to-end healthcare data pipeline and KPI dashboard.

This project demonstrates SQL, Python, Pandas, PySpark, ETL design, data validation, KPI reporting, and dashboard preparation.

The business problem is that healthcare operations teams need accurate reporting around patient visits, revenue, cost, length of stay, readmission rate, and satisfaction. Manual reporting can create delays and inconsistent KPI definitions.

The project is organized into raw data, processed data, scripts, SQL queries, notebooks, dashboard instructions, and documentation.

The main ETL pipeline loads raw healthcare operations data, performs validation checks, cleans invalid records, creates derived fields, and generates dashboard-ready KPI outputs.

The validation checks identify missing patient IDs, duplicate visit IDs, negative revenue, invalid length of stay, and invalid admit or discharge dates.

After cleaning, the pipeline creates metrics such as patient visit count, total revenue, total cost, average length of stay, readmission rate, average satisfaction score, margin rate, and high-cost case flag.

I also included SQL queries to show data quality checks, duplicate validation, KPI reporting, and anomaly detection.

The optional PySpark script shows how the same transformation logic can scale in a distributed data environment.

For dashboarding, I would load monthly_department_kpi_summary.csv into Power BI and create executive, operational, and data quality pages.

Overall, this project shows my ability to build automated data pipelines, validate and clean data, create KPI frameworks, and translate data into clear business insights.