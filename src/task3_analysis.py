
# Week 1 Assessment - Task 3
# NumPy, Pandas and Matplotlib

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Project folders

project = Path(__file__).resolve().parents[1]
data_folder = project / "data"
reports = project / "reports"

reports.mkdir(exist_ok=True)


# PART 1 - NUMPY

print("=" * 50)
print("NUMPY - STUDENT MARKS ANALYSIS")
print("=" * 50)

marks = np.array([
    [75, 80, 85],
    [65, 70, 75],
    [88, 92, 90],
    [55, 60, 65]
])

print("\nMarks array:")
print(marks)

print("\nShape:", marks.shape)

print("Student averages:", marks.mean(axis=1))
print("Subject averages:", marks.mean(axis=0))

# Broadcasting - add five grace marks

grace_marks = marks + 5

print("\nMarks after adding 5 grace marks:")
print(grace_marks)

# Weighted scores

weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)

print("\nWeighted scores:", weighted_scores)


# PART 2 - PANDAS DATA EXPLORATION

print("\n" + "=" * 50)
print("PANDAS - EMPLOYEE DATA EXPLORATION")
print("=" * 50)

employees = pd.read_csv(data_folder / "employees.csv")

print("\nFirst five rows:")
print(employees.head())

print("\nDataset information:")
employees.info()

print("\nStatistical summary:")
print(employees.describe())

print("\nUsing loc:")
print(employees.loc[:, ["name", "salary"]])

print("\nUsing iloc:")
print(employees.iloc[:3, :3])

print("\nEmployees earning above 50000:")
print(employees[employees["salary"] > 50000])

print("\nEmployees from Chennai:")
print(employees[employees["city"] == "Chennai"])


# PART 3 - DATA CLEANING

print("\n" + "=" * 50)
print("DATA CLEANING")
print("=" * 50)

# Create a separate dirty dataset for practice.
# The original employees.csv remains unchanged.

dirty = employees.copy()

dirty["salary"] = dirty["salary"].astype(float)

# Introduce two missing salary values

dirty.loc[dirty["id"].isin([2, 6]), "salary"] = np.nan

# Introduce one duplicate row

dirty = pd.concat(
    [dirty, dirty.iloc[[0]]],
    ignore_index=True
)

dirty.to_csv(
    data_folder / "dirty_employees.csv",
    index=False
)

print("\nDirty dataset:")
print(dirty)

print("\nMissing values before cleaning:")
print(dirty.isnull().sum())

print("Duplicate rows:", dirty.duplicated().sum())

# Remove duplicates before calculating the median

clean = dirty.drop_duplicates().copy()

# Fill missing salaries using median

median_salary = clean["salary"].median()

clean["salary"] = clean["salary"].fillna(median_salary)

# Correct data types

clean = clean.astype({
    "id": "int64",
    "name": "string",
    "department": "string",
    "salary": "float64",
    "city": "string"
})

clean = clean.reset_index(drop=True)

print("\nMedian salary used:", median_salary)

print("\nCleaned dataset:")
print(clean)

print("\nMissing values after cleaning:")
print(clean.isnull().sum())

print("Remaining duplicates:", clean.duplicated().sum())

print("\nCorrected data types:")
print(clean.dtypes)

clean.to_csv(
    data_folder / "clean_employees.csv",
    index=False
)


# PART 4 - GROUPBY AND AGGREGATION

print("\n" + "=" * 50)
print("DEPARTMENT SALARY ANALYSIS")
print("=" * 50)

department_summary = clean.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).round(2)

print("\nDepartment summary:")
print(department_summary)

department_summary.to_csv(
    reports / "department_summary.csv"
)


# PART 5 - MERGING DATASETS

print("\n" + "=" * 50)
print("PANDAS MERGE OPERATIONS")
print("=" * 50)

departments = pd.read_csv(
    data_folder / "departments.csv"
)

# Inner join

inner_join = pd.merge(
    clean,
    departments,
    on="department",
    how="inner"
)

print("\nInner join:")
print(inner_join)

# Left join

left_join = pd.merge(
    clean,
    departments,
    on="department",
    how="left"
)

print("\nLeft join:")
print(left_join)

# Outer join

outer_join = pd.merge(
    clean,
    departments,
    on="department",
    how="outer",
    indicator=True
)

print("\nOuter join:")
print(outer_join)

# Find departments with no employees

no_employees = outer_join.loc[
    outer_join["_merge"] == "right_only",
    "department"
]

print("\nDepartments with no employees:")
print(no_employees.tolist())

inner_join.to_csv(reports / "inner_join.csv", index=False)
left_join.to_csv(reports / "left_join.csv", index=False)
outer_join.to_csv(reports / "outer_join.csv", index=False)


# PART 6 - DATA VISUALIZATION

print("\n" + "=" * 50)
print("MATPLOTLIB CHARTS")
print("=" * 50)


# Chart 1 - Bar chart

plt.figure(figsize=(8, 5))

plt.bar(
    department_summary.index,
    department_summary["average_salary"],
    color="steelblue",
    label="Average salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary (INR)")
plt.legend()
plt.tight_layout()

plt.savefig(
    reports / "01_department_salary.png",
    dpi=150
)

plt.close()


# Chart 2 - Histogram

plt.figure(figsize=(8, 5))

plt.hist(
    clean["salary"],
    bins=5,
    color="seagreen",
    edgecolor="black",
    label="Employees"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()

plt.savefig(
    reports / "02_salary_histogram.png",
    dpi=150
)

plt.close()


# Chart 3 - Scatter plot

plt.figure(figsize=(8, 5))

plt.scatter(
    clean["id"],
    clean["salary"],
    color="darkorange",
    s=80,
    label="Employee salary"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary (INR)")
plt.xticks(clean["id"])
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    reports / "03_salary_scatter.png",
    dpi=150
)

plt.close()


# Chart 4 - Sorted salary line chart

sorted_salaries = clean["salary"].sort_values().to_numpy()

plt.figure(figsize=(8, 5))

plt.plot(
    range(1, len(sorted_salaries) + 1),
    sorted_salaries,
    marker="o",
    color="purple",
    label="Sorted salaries"
)

plt.title("Employee Salaries in Ascending Order")
plt.xlabel("Salary Rank")
plt.ylabel("Salary (INR)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    reports / "04_salary_line.png",
    dpi=150
)

plt.close()


# PART 7 - CHART INSIGHTS

print("\nCHART INSIGHTS")

insights = [
    "Bar chart: Finance has the highest average salary.",
    "Histogram: Salaries range from INR 30000 to INR 90000.",
    "Scatter: Employee ID 5 has the highest salary.",
    "Line chart: The median salary after cleaning is INR 64000."
]

for insight in insights:
    print(insight)

with open(
    reports / "chart_insights.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("\n".join(insights))

print("\nAll four charts saved successfully.")
print("Reports folder:", reports)
print("\nTask 3 completed successfully.")
