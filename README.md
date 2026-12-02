# Week 1 Assessment - Python & Data Engineering

## Setup
```bash
git clone <your-repo-url>
cd week1-assessment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then put your own API_KEY inside
```

## Run
```bash
python src/task1.py
python src/task2.py
python src/task3.py
```

## Summary of findings
1. There are 8 employees in 4 departments; IT has the most (3).
2. 5 of the 8 employees earn more than 50,000 (high earners).
3. Finance has the highest average salary, Sales the lowest.
4. Marketing is in departments.csv but has no employees (found with the outer join).
5. Chennai has 4 employees, the most of any city.

## Decisions
- `.env` is in `.gitignore`; `.env.example` shows the format.
- `.get()` is used for nested JSON so missing fields don't crash the script.
- Median is used to fill missing salaries because it is not affected by outliers.
