from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
REPORTS = BASE / "reports"

print("----- NumPy -----")
marks = np.array([
    [78, 85, 90],
    [65, 70, 72],
    [88, 92, 95],
    [55, 60, 58],
])
print("Shape:", marks.shape)
print("Student averages:", marks.mean(axis=1).round(2))
print("Subject averages:", marks.mean(axis=0).round(2))

with_grace = marks + 5
print("After 5 grace marks:\n", with_grace)

weights = np.array([0.5, 0.3, 0.2])
print("Weighted scores:", np.dot(marks, weights).round(2))

print("\n----- Pandas basics -----")
emp = pd.read_csv(DATA / "employees.csv")
emp.info()
print(emp.describe())
print("First row (iloc):\n", emp.iloc[0])
print("Name and salary of rows 0-2 (loc):\n", emp.loc[0:2, ["name", "salary"]])
print("IT employees:\n", emp[emp["department"] == "IT"])

print("\n----- Cleaning -----")
dirty = pd.read_csv(DATA / "employees_dirty.csv")
print("Rows before:", len(dirty), "| missing salaries:", dirty["salary"].isna().sum())

dirty = dirty.drop_duplicates()
dirty["salary"] = dirty["salary"].fillna(dirty["salary"].median())
dirty["salary"] = dirty["salary"].astype(int)       # was float because of NaN
dirty["id"] = dirty["id"].astype(int)
print("Rows after:", len(dirty), "| missing salaries:", dirty["salary"].isna().sum())

print("\n----- Groupby -----")

summary = emp.groupby("department").agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
).reset_index()
print(summary)
print("Headcount:", " | ".join(f"{d} {c}" for d, c in zip(summary["department"], summary["headcount"])))

dept = pd.read_csv(DATA / "departments.csv")

print("\nInner join:\n", pd.merge(summary, dept, on="department", how="inner"))
print("\nLeft join:\n", pd.merge(summary, dept, on="department", how="left"))
outer = pd.merge(summary, dept, on="department", how="outer")
print("\nOuter join:\n", outer)

empty = outer[outer["headcount"].isna()]["department"].tolist()
print("Department with no employees:", empty)

REPORTS.mkdir(exist_ok=True)

# 1. bar
plt.figure(figsize=(7, 4))
plt.bar(summary["department"], summary["avg_salary"], color="steelblue", label="Average salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary (Rs)")
plt.legend()
plt.tight_layout()
plt.savefig(REPORTS / "bar_avg_salary.png")
plt.close()
print("\nBar insight: Finance has the highest average salary and Sales the lowest.")

# 2. histogram
plt.figure(figsize=(7, 4))
plt.hist(emp["salary"], bins=5, color="orange", edgecolor="black", label="Employees")
plt.title("Salary Distribution")
plt.xlabel("Salary (Rs)")
plt.ylabel("Number of employees")
plt.legend()
plt.tight_layout()
plt.savefig(REPORTS / "hist_salary.png")
plt.close()
print("Histogram insight: Most employees earn between 45k and 75k.")

# 3. scatter
plt.figure(figsize=(7, 4))
for city, grp in emp.groupby("city"):
    plt.scatter(grp["id"], grp["salary"], label=city, s=70)
plt.title("Employee ID vs Salary by City")
plt.xlabel("Employee ID")
plt.ylabel("Salary (Rs)")
plt.legend()
plt.tight_layout()
plt.savefig(REPORTS / "scatter_id_salary.png")
plt.close()
print("Scatter insight: The highest salary is in Mumbai, and Chennai has a wide spread.")

# 4. line
plt.figure(figsize=(7, 4))
plt.plot(emp["id"], emp["salary"], marker="o", color="green", label="Salary")
plt.title("Salary by Employee ID")
plt.xlabel("Employee ID")
plt.ylabel("Salary (Rs)")
plt.legend()
plt.tight_layout()
plt.savefig(REPORTS / "line_salary.png")
plt.close()
print("Line insight: Salary rises up to ID 5 then drops, so ID order does not predict pay.")