# 📊 People Analytics Dashboard

*Analysing workforce data to uncover attrition trends, diversity insights, performance patterns, and salary equity empowering HR and business leaders to make evidence-based people decisions.*

---

## 🎯 Project Overview
This project simulates a real-world People Analytics use case within a South African financial services context. It covers a complete, end-to-end analytical data lifecycle: pipeline generation $\rightarrow$ data normalization $\rightarrow$ exploratory analysis $\rightarrow$ statistical visualization.

### Key Business Questions Answered:
* Which business units carry the highest operational attrition risks?
* How transformation-compliant is the workforce relative to national Employment Equity goals?
* Is there a clear statistical relationship between performance ratings and salary scaling?
* Which job levels and demographic groups experience the highest turnover patterns?

---

## 🛠️ Tech Stack & Architecture
* **Language:** Python 3.x
* **Data Manipulation:** Pandas, NumPy
* **Visualisation Layer:** Matplotlib, Seaborn
* **Database Emulation:** Normalized CSV dataset structure

### 📁 Project Structure Tree
```text
people-analytics/
│
├── data/
│   └── hr_data.csv             
│
├── scripts/
│   ├── generate_data.py         
│   └── people_analytics.py     
│
├── visuals/                    
│   ├── attrition_by_department.png
│   ├── attrition_by_level.png
│   ├── attrition_by_race.png
│   ├── attrition_by_gender.png
│   ├── diversity_overview.png
│   ├── performance_distribution.png
│   ├── salary_by_department.png
│   └── salary_vs_performance.png
│
└── README.md                   
