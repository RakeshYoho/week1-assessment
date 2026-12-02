#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment - Employee Analysis
# 

# ## 1. Load the data

# In[ ]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

emp = pd.read_csv('../data/employees.csv')
dept = pd.read_csv('../data/departments.csv')
emp.head()


# ## 2. Timing a groupby (%timeit)

# In[ ]:


get_ipython().run_line_magic('timeit', "emp.groupby('department')['salary'].mean()")


# ## 3. Headcount and salary per department

# In[ ]:


summary = emp.groupby('department').agg(headcount=('id','count'), avg_salary=('salary','mean'), max_salary=('salary','max')).reset_index()
summary


# ## 4. Outer join - find department with no employees

# In[ ]:


outer = pd.merge(summary, dept, on='department', how='outer')
outer[outer['headcount'].isna()]


# ## 5. Chart

# In[ ]:


plt.bar(summary['department'], summary['avg_salary'], label='Average salary')
plt.title('Average Salary by Department')
plt.xlabel('Department')
plt.ylabel('Salary (Rs)')
plt.legend()
plt.show()

