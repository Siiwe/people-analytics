import pandas as pd
import numpy as np
import os

# Set seed for reproducibility
np.random.seed(42)

# Create directory
os.makedirs('../data', exist_ok=True)

n_samples = 300

# Generating baseline categorical structures
departments = ['Technology', 'Finance', 'Operations', 'Risk & Compliance', 'Human Resources']
dep_probs = [0.35, 0.25, 0.20, 0.12, 0.08]

job_levels = ['Junior', 'Intermediate', 'Senior', 'Executive']
level_probs = [0.45, 0.35, 0.15, 0.05]

race_groups = ['Black African', 'Coloured', 'Indian', 'White']
race_probs = [0.55, 0.15, 0.10, 0.20]  # Simulating common corporate demographic splits

genders = ['Female', 'Male']

# Create base lists
emp_ids = [f"EMP{i:03d}" for i in range(1, n_samples + 1)]
assigned_deps = np.random.choice(departments, size=n_samples, p=dep_probs)
assigned_levels = np.random.choice(job_levels, size=n_samples, p=level_probs)
assigned_race = np.random.choice(race_groups, size=n_samples, p=race_probs)
assigned_gender = np.random.choice(genders, size=n_samples)

# Initialize data frame parameters
data = {
    'employee_id': emp_ids,
    'department': assigned_deps,
    'job_level': assigned_levels,
    'race': assigned_race,
    'gender': assigned_gender
}

df = pd.DataFrame(data)

# Generate logic-driven numeric metrics
def generate_metrics(row):
    # Base tenure based on job level
    if row['job_level'] == 'Junior':
        tenure = np.random.randint(1, 24)
        base_salary = np.random.normal(250000, 30000)
    elif row['job_level'] == 'Intermediate':
        tenure = np.random.randint(18, 60)
        base_salary = np.random.normal(500000, 60000)
    elif row['job_level'] == 'Senior':
        tenure = np.random.randint(48, 120)
        base_salary = np.random.normal(900000, 100000)
    else: # Executive
        tenure = np.random.randint(60, 180)
        base_salary = np.random.normal(1600000, 250000)
        
    # Generate Performance Score (1-5 scale)
    perf_score = np.random.choice([1, 2, 3, 4, 5], p=[0.05, 0.15, 0.55, 0.18, 0.07])
    
    # Introduce weak differentiation to spark the equity insight
    salary = base_salary + (perf_score * 5000) 
    
    # Attrition Risk calculation (Probability based on level and tenure)
    # Junior staff with low tenure or departments like Technology generally exhibit higher velocity
    churn_prob = 0.10
    if row['job_level'] == 'Junior':
        churn_prob += 0.15
    if row['department'] in ['Technology', 'Operations']:
        churn_prob += 0.05
    if perf_score == 5: # High performers sometimes leave if salaries aren't highly differentiated
        churn_prob += 0.05
        
    churned = np.random.choice([0, 1], p=[max(0, 1 - churn_prob), min(1, churn_prob)])
    
    return pd.Series([tenure, round(salary, 2), perf_score, churned])

df[['tenure_months', 'annual_salary_zar', 'performance_score', 'churned']] = df.apply(generate_metrics, axis=1)

# Export
df.to_csv('../data/hr_data.csv', index=False)
print(f"📊 Dataset generated successfully with {n_samples} rows in '../data/hr_data.csv'.")