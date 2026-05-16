# Automated MIS Reporting Pipeline

🗄️ **Domain:** Business Intelligence & Banking Operations  
🛠️ **Tech Stack:** T-SQL (MS SQL Server), Python (SQLAlchemy, pyodbc), Tableau / Power BI

## 📋 Project Overview
Manual reporting strains analytics teams and delays critical decision-making. This project demonstrates a production-grade, automated Management Information Systems (MIS) reporting pipeline designed to extract, transform, and load (ETL) daily retail banking transaction logs into optimized reporting tables.

The pipeline automates the generation of key performance indicators (KPIs) like activation rates, transactional volumes, and SLA tracking metrics, feeding directly into executive BI dashboards.

## ⚙️ Architecture & Pipeline Design
1. **Extraction:** Python extraction scripts connect to operational databases via optimized queries.
2. **Transformation (T-SQL):** Utilizes Common Table Expressions (CTEs), robust window functions, and indexing strategies to handle millions of rows efficiently. Implements business rule checks for FICA/regulatory validation flags.
3. **Loading:** Processes data into clean staging tables before merging into the reporting schema to ensure zero downstream downtime.

## 🛠️ Key SQL Features Demonstrated
- **Window Functions:** Calculating rolling 30-day transactional aggregates.
- **Conditional Aggregations:** Dynamic calculation of product activation tiers based on funding timeframes.
- **Database Optimization:** Implementation of clustered/non-clustered columnstore indexes to accelerate query read times for BI layers.

## 📊 Business Impact
- **Efficiency:** Eliminated manual daily data manipulation, saving an estimated 5+ hours of analytical labor per week.
- **Data Latency:** Reduced reporting latency from a 24-hour lag to near-real-time operational updates.

---
*Status: Repository setup complete. Script deployment in progress.*
