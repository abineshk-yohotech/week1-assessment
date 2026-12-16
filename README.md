
# Week 1 Assessment - Employee Data Analysis

## Author

Abinesh K

## Project Overview

This repository contains my Week 1 assessment for
Forward Deployed Engineer training.

## Tasks Completed

- Task 1: Python fundamentals, OOP and error handling.
- Task 2: File handling, REST APIs and environment variables.
- Task 3: NumPy, Pandas, data cleaning and Matplotlib.
- Task 4: Git, GitHub, terminal and Jupyter Notebook.

## Setup Instructions

1. Clone the repository.
2. Create a virtual environment using `python -m venv .venv`.
3. Install dependencies using `pip install -r requirements.txt`.
4. Create a local `.env` file with `API_KEY=week1_demo_key`.
5. Run the Python scripts from the project root.
6. Open the notebook and select the virtual environment.

## Python Scripts

- `src/task1_python_core.py`
- `src/task2_files_api.py`
- `src/task3_analysis.py`
- `src/task4_notebook_export.py`

## Jupyter Notebook

`notebooks/employee_analysis.ipynb`

## Summary of Findings

1. Eight employee records remain after removing duplicates.
2. Five employees in the original dataset earn above INR 50,000.
3. IT has the highest headcount with three employees.
4. Finance has the highest average salary of INR 90,000.
5. Marketing has no employees in the supplied employee dataset.

## Data Cleaning

Missing salary values were filled using the median of INR 64,000.
The original employee dataset was preserved.

## Reports

The reports folder contains four PNG charts, department summaries,
merged datasets and chart insights.

## Security

The .env file and virtual environment are excluded from Git.
The API uses a demonstration key, not a real secret.