# 📊 YouTube Data Engineering Pipeline

An end-to-end Data Engineering project that processes YouTube trending data, builds a structured data warehouse using MySQL, and generates analytical insights.

---

## 🚀 Project Overview

This project demonstrates:

- Data extraction from raw CSV
- Data cleaning and validation using Python
- Idempotent data loading into MySQL
- Star schema (Data Warehouse) modeling
- Analytical SQL queries for business insights

Dataset: YouTube Trending Video Dataset (Kaggle)

---

## 🏗 Architecture

Raw CSV  
⬇  
Data Cleaning (Python - Pandas)  
⬇  
MySQL OLTP Table (`youtube_videos`)  
⬇  
Data Warehouse (Star Schema)  
⬇  
Analytical Queries  

---

## 🛠 Tech Stack

- Python 3
- Pandas
- MySQL
- SQL
- VS Code
- Git & GitHub

---

## 📂 Project Structure

```
youtube-data-engineering/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── scripts/
│   ├── data_cleaning.py
│   └── load_to_mysql.py
│
├── sql/
│   ├── create_database.sql
│   ├── create_table.sql
│   └── analysis_queries.sql
│
└── README.md
```

---

## 🔄 How To Run

### 1️⃣ Create Database & Tables

```sql
SOURCE sql/create_database.sql;
SOURCE sql/create_table.sql;
```

### 2️⃣ Run ETL Pipeline

```bash
python3 scripts/data_cleaning.py
python3 scripts/load_to_mysql.py
```

### 3️⃣ Populate Data Warehouse

Run warehouse population queries inside MySQL.

### 4️⃣ Run Analytics

```sql
SOURCE sql/analysis_queries.sql;
```

---

## ⭐ Key Features

- Composite Primary Key (`video_id`, `trending_date`)
- Duplicate-safe loading (`ON DUPLICATE KEY UPDATE`)
- Data validation for invalid dates
- Star schema design (Fact + Dimension tables)
- Business metrics (Engagement rate, channel performance)

---

## 📊 Sample Analytics

- Top performing channels by total views
- Monthly trending volume
- Engagement rate by category
- Most consistently trending videos

---

## 🧠 What I Learned

- Schema design & normalization
- Data validation before loading
- Handling duplicates & primary key conflicts
- FULL_GROUP_BY SQL mode behavior
- Building idempotent ETL pipelines
- Star schema modeling for analytics

---

## 📌 Future Improvements

- Incremental loading logic
- Dockerization
- Cloud deployment (Azure / AWS)
- BI Dashboard integration (Power BI / Tableau)

---

## 👨‍💻 Author

Asweth C R  
Aspiring Data Engineer