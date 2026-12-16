#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment - Employee Data Analysis
# 
# **Name:** Abinesh K
# 
# ## Objective
# 
# Analyse employee data using NumPy, Pandas and Matplotlib.
# Clean missing values, remove duplicates, compare departments
# and present useful findings.

# In[ ]:


from pathlib import Path
import numpy as np
import pandas as pd
from IPython.display import display, Image

project = Path.cwd()

if not (project / "data" / "employees.csv").exists():
    project = project.parent

data = project / "data"
reports = project / "reports"

employees = pd.read_csv(data / "employees.csv")

display(employees)


# ## 1. NumPy Student Marks Analysis
# 
# Calculate averages, grace marks and weighted scores.

# In[ ]:


marks = np.array([
    [75, 80, 85],
    [65, 70, 75],
    [88, 92, 90],
    [55, 60, 65]
])

print("Shape:", marks.shape)
print("Student averages:", marks.mean(axis=1))
print("Subject averages:", marks.mean(axis=0))
print("Grace marks:\n", marks + 5)
print("Weighted scores:", np.dot(marks, [0.3, 0.3, 0.4]))


# ## 2. Employee Data Cleaning
# 
# Remove duplicate records and fill missing salaries using
# the median salary without changing the original dataset.

# In[ ]:


dirty = pd.read_csv(data / "dirty_employees.csv")

print("Missing values before cleaning:")
print(dirty.isnull().sum())

print("Duplicates before cleaning:", dirty.duplicated().sum())

clean = dirty.drop_duplicates().copy()

clean["salary"] = clean["salary"].fillna(
    clean["salary"].median()
)

print("\nMissing values after cleaning:")
print(clean.isnull().sum())

print("Duplicates after cleaning:", clean.duplicated().sum())

display(clean)


# ## 3. Department Analysis and Merging

# In[ ]:


summary = clean.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).round(2)

display(summary)

departments = pd.read_csv(data / "departments.csv")

merged = pd.merge(
    clean,
    departments,
    on="department",
    how="outer",
    indicator=True
)

display(merged)

print("Departments with no employees:")

print(
    merged.loc[
        merged["_merge"] == "right_only",
        "department"
    ].tolist()
)


# ## 4. Performance Testing
# 
# Measure the execution time of a Pandas salary calculation
# using the Jupyter timeit magic command.

# In[ ]:


from timeit import timeit

elapsed = timeit(lambda: clean["salary"].mean(), number=1000)

print("Average execution time:", elapsed / 1000, "seconds")


# ## 5. Data Visualization and Findings

# In[ ]:


charts = [
    "01_department_salary.png",
    "02_salary_histogram.png",
    "03_salary_scatter.png",
    "04_salary_line.png"
]

for chart in charts:
    display(Image(filename=str(reports / chart)))

print((reports / "chart_insights.txt").read_text(encoding="utf-8"))


# ## Conclusion
# 
# - Eight employee records are available after cleaning.
# - IT has the highest employee headcount of three.
# - Finance has the highest average salary of INR 90,000.
# - Missing salaries were filled using a median of INR 64,000.
# - Marketing has no employees in the supplied employee dataset.
