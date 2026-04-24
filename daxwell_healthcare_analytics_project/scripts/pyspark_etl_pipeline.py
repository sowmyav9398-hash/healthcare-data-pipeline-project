from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, date_format, countDistinct, sum as spark_sum, avg, when

spark = SparkSession.builder.appName("HealthcareAnalyticsPipeline").getOrCreate()

raw = spark.read.option("header", True).option("inferSchema", True).csv("data/raw/healthcare_operations_raw.csv")

clean = (
    raw.dropna(subset=["patient_id","visit_id"])
       .dropDuplicates(["visit_id"])
       .withColumn("admit_date", to_date(col("admit_date")))
       .withColumn("discharge_date", to_date(col("discharge_date")))
       .filter(col("revenue") >= 0)
       .filter(col("length_of_stay") > 0)
       .filter(col("discharge_date") >= col("admit_date"))
       .withColumn("admit_month", date_format(col("admit_date"), "yyyy-MM"))
       .withColumn("margin", col("revenue") - col("cost"))
       .withColumn("margin_rate", when(col("revenue") > 0, col("margin") / col("revenue")).otherwise(0))
)

kpi = clean.groupBy("admit_month","department").agg(
    countDistinct("visit_id").alias("patient_visits"),
    spark_sum("revenue").alias("total_revenue"),
    spark_sum("cost").alias("total_cost"),
    avg("length_of_stay").alias("avg_length_of_stay"),
    avg("readmission_flag").alias("readmission_rate"),
    avg("patient_satisfaction_score").alias("avg_satisfaction"),
    avg("margin_rate").alias("avg_margin_rate")
)

clean.write.mode("overwrite").option("header", True).csv("data/processed/spark_clean")
kpi.write.mode("overwrite").option("header", True).csv("data/processed/spark_kpi")
spark.stop()