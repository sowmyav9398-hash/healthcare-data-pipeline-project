import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/processed/healthcare_operations_clean.csv")

print("Total visits:", df["visit_id"].nunique())
print("Total revenue:", df["revenue"].sum())
print("Average LOS:", df["length_of_stay"].mean())
print("Readmission rate:", df["readmission_flag"].mean() * 100)

df.groupby("department")["revenue"].sum().sort_values(ascending=False).plot(kind="bar", title="Revenue by Department")
plt.tight_layout()
plt.show()