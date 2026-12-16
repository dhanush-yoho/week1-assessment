# Week 1 Assessment — Employee Analysis

Project status: analysis complete on feature branch.

## Setup

1. Create a virtual environment: `py -m venv .venv`
2. Activate it in PowerShell: `.\.venv\Scripts\Activate.ps1`
3. Install dependencies: `python -m pip install numpy pandas matplotlib jupyter`
4. Open and run `notebooks/employee_analysis.ipynb` from the project folder.
5. Export the notebook with `py -m jupyter nbconvert --to script notebooks/employee_analysis.ipynb --output-dir src`

## Five-line summary of findings

1. The dataset contains 8 employees across 4 departments and 3 cities.
2. Average salary is 58,500; median salary is 56,000; recorded salaries range from 30,000 to 90,000.
3. Department headcounts are Sales 2, HR 2, IT 3, and Finance 1.
4. Finance has the highest average salary (90,000), while Sales has the lowest (41,000).
5. Mumbai has the highest city average salary (69,000); salary currency is unspecified.

## Project files

- `data/employees.csv` — employee input data.
- `notebooks/employee_analysis.ipynb` — analysis notebook.
- `src/employee_analysis.py` — Python export of the notebook.