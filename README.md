# 🏏 Cricket Data Analysis

> **Data Science Project | Python · SQL · Power BI · Tableau · Machine Learning**

---

## 📌 Project Overview

This project analyses cricket performance data to identify key trends, KPIs, and player insights using Python, SQL, and interactive dashboards. A machine learning model was built to classify player performance into tiers (High / Medium / Low).

---

## 🎯 Objectives

- Extract and clean cricket data using **Python (Pandas)** and **SQL**
- Perform **Exploratory Data Analysis (EDA)** and statistical modelling
- Engineer key performance metrics: Strike Rate, Batting Average, Economy Rate, Bowling Average
- Build **interactive dashboards** in **Power BI** and **Tableau**
- Apply **Machine Learning** (Random Forest, Logistic Regression) for performance classification

---

## 🗂️ Project Structure

```
cricket-data-analysis/
│
├── data/
│   ├── raw/                  # Raw dataset (not tracked in Git)
│   └── processed/            # Cleaned dataset (not tracked in Git)
│
├── notebooks/
│   └── cricket_analysis.ipynb    # End-to-end analysis notebook
│
├── scripts/
│   ├── data_cleaning.py      # Data loading, cleaning & feature engineering
│   ├── eda.py                # EDA plots and summary statistics
│   ├── ml_model.py           # ML model training & evaluation
│   └── queries.sql           # SQL queries for data extraction & KPIs
│
├── dashboards/
│   ├── cricket_dashboard.pbix    # Power BI dashboard
│   └── cricket_dashboard.twbx   # Tableau dashboard
│
├── outputs/                  # Generated charts and visuals
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔑 Key Features & KPIs

| Metric | Description |
|---|---|
| Strike Rate | Runs per 100 balls faced |
| Batting Average | Runs per innings |
| Economy Rate | Runs conceded per over |
| Bowling Average | Runs per wicket |
| Performance Tier | ML-classified: High / Medium / Low |

---

## 🤖 Machine Learning

| Model | Purpose |
|---|---|
| Random Forest Classifier | Performance tier prediction |
| Logistic Regression | Baseline classification |

**Target Variable:** Performance tier (High / Medium / Low) based on runs scored  
**Features:** Strike Rate, Batting Average, Economy Rate, Bowling Average, Wickets

---

## 📊 Dashboards

Power BI and Tableau dashboards include:
- Top 10 Run Scorers
- Team-level KPI comparisons
- Bowling efficiency analysis
- Format breakdown (T20 / ODI / Test)

---

## ⚙️ Setup & Usage

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/cricket-data-analysis.git
cd cricket-data-analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your dataset
Place your CSV file at: `data/raw/cricket_data.csv`

### 4. Run the scripts
```bash
# Clean data
python scripts/data_cleaning.py

# Run EDA
python scripts/eda.py

# Train ML model
python scripts/ml_model.py
```

### 5. Or use the Jupyter Notebook
```bash
jupyter notebook notebooks/cricket_analysis.ipynb
```

---

## 🛠️ Tech Stack

`Python` `Pandas` `NumPy` `Matplotlib` `Scikit-learn` `SQL` `Power BI` `Tableau` `Jupyter`

---

## 👤 Author

**Prasanna Kumar Malapati**  
MSc Data Science — York St John University  
📧 prasannamalapati2003@gmail.com
