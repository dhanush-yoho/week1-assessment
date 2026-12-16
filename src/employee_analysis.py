#!/usr/bin/env python
# coding: utf-8

# # Employee Data Analysis
# 
# ## Question
# 
# What does the employee dataset show about salary levels across departments?
# 
# ## Data
# 
# This notebook analyzes the employee CSV stored in the project's `data` folder.

# In[2]:


from pathlib import Path

import pandas as pd

# Support running with either the project folder or notebooks folder as the working directory.
project_root = Path.cwd()
if not (project_root / "data").exists():
    project_root = project_root.parent

csv_path = project_root / "data" / "employees.csv"
df = pd.read_csv(csv_path)

display(df.head())
print("Rows and columns:", df.shape)
df.info()

# Summarize the overall salary distribution.
salary_summary = df["salary"].agg(
    ["mean", "median", "min", "max", "std"]
)
display(salary_summary)

# Compare headcount and average salary by department.
department_summary = df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
)
display(department_summary)

# Compare average salaries by city.
city_summary = (
    df.groupby("city")["salary"]
    .mean()
    .sort_values(ascending=False)
)
display(city_summary)

get_ipython().run_line_magic('timeit', 'df["salary"].mean()')


# In[ ]:




