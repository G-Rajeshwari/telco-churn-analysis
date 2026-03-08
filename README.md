# 📊 Telco Customer Churn Analysis

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![PowerBI](https://img.shields.io/badge/Power_BI-Dashboard-yellow?logo=powerbi)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikit-learn)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

> **Analyzing 7,043 telecom customers to uncover churn drivers and deliver actionable business recommendations using Python EDA, Machine Learning, and Power BI.**

---

## 📌 Project Overview

Customer churn is one of the most critical challenges in the telecom industry. Losing a customer costs 5–10× more than retaining one. This project performs end-to-end churn analysis — from raw data cleaning to ML model comparison — and presents findings in an interactive Power BI dashboard.

**Key Result:** Identified that **month-to-month contract customers churn at 42%** — 10× higher than two-year contract customers (3%). Targeting this segment alone could save significant monthly revenue.

---

## 📂 Project Structure

```
telco-churn-analysis/
│
├── TelcoCustomerChurn.ipynb          # Main EDA + ML notebook
├── TelcoChurn_DataAnalysis.ipynb     # Deep-dive analysis notebook  
├── WA_Fn-UseC_-Telco-Customer-Churn.csv  # Dataset (7,043 customers)
├── Telco_Customer_Churn_Dashboard.pdf    # Power BI dashboard export
└── README.md
```

---

## 🗂️ Dataset

| Property | Value |
|---|---|
| Source | IBM Sample Dataset (Kaggle) |
| Customers | 7,043 |
| Features | 21 |
| Target Variable | Churn (Yes/No) |
| Churn Rate | 26.5% |

**Key Features:** CustomerID, Tenure, MonthlyCharges, TotalCharges, Contract, PaymentMethod, InternetService, TechSupport, StreamingTV, Churn

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python (Jupyter Notebook) | Data cleaning, EDA, ML modeling |
| Pandas, NumPy | Data manipulation |
| Matplotlib, Seaborn | Static visualizations |
| Scikit-Learn | ML models (Logistic Regression, Random Forest, Gradient Boosting) |
| Power BI | Interactive dashboard |

---

## 🔍 Exploratory Data Analysis

### Data Cleaning
- Converted `TotalCharges` from string → numeric (11 missing values dropped)
- Encoded categorical variables using Label Encoding & One-Hot Encoding
- Created `tenure_band` feature: binned tenure into 6 groups (0–12, 13–24, etc.)

### Key Findings

| Factor | Finding |
|---|---|
| **Contract Type** | Month-to-month: **42% churn** vs Two-year: **3% churn** |
| **Tenure** | First 12 months: **45% churn** → drops below 10% after 5 years |
| **Payment Method** | Electronic check: **45% churn** (highest risk) |
| **Monthly Charges** | Customers paying >$80/month churn significantly more |
| **Internet Service** | Fiber optic customers churn more than DSL |
| **Tech Support** | No tech support → much higher churn rate |

---

## 🤖 Machine Learning Models

Three classification models trained to predict churn:

| Model | Accuracy | ROC-AUC |
|---|---|---|
| Logistic Regression | ~80% | ~0.84 |
| Random Forest | ~79% | ~0.82 |
| Gradient Boosting | ~80% | ~0.84 |

**Features used:** All 21 original features after encoding  
**Train/Test Split:** 80/20 with stratification

---

## 📊 Power BI Dashboard

The interactive dashboard includes:

- **KPI Cards:** Total Customers (7K), Churned Customers (939), Churn % (26.9%), Avg Monthly Charges ($65.20)
- **Churned Customers by Contract** — bar chart showing month-to-month dominance
- **Churn % by Tenure** — line chart showing sharp decline from 65% → 2%
- **Churned by Payment Method** — donut chart (Electronic check = 55.6% of churned)
- **Monthly Charges vs Churn** — distribution chart
- **Filters:** Gender, Internet Service, Senior Citizen, Contract Type

📄 Dashboard PDF exported: `Telco_Customer_Churn_Dashboard.pdf`

---

## 📈 Key Business Insights

1. **Month-to-month contracts are the #1 churn driver** — 842 out of 939 churned customers were on monthly plans
2. **New customers need special attention** — 45% churn in first 12 months; onboarding programs are critical
3. **Electronic check users are high risk** — 55.6% of all churned customers use this payment method
4. **High monthly charges increase churn** — customers paying >$80 are significantly more likely to leave
5. **Fiber optic + no tech support = dangerous combination** — highest churn segment

---

## 💡 Business Recommendations

| Priority | Action | Expected Impact |
|---|---|---|
| 🔴 High | Offer discounts to switch month-to-month → annual contracts | Reduce churn by ~15% |
| 🔴 High | Retention campaigns for customers in first 12 months | Target highest-risk window |
| 🟡 Medium | Incentivize auto-pay (credit card/bank transfer) over electronic check | Reduce payment-related churn |
| 🟡 Medium | Bundle tech support with fiber optic packages | Address high fiber churn |
| 🟢 Low | Flexible pricing tiers for >$80/month customers | Retain price-sensitive segment |

---

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/G-Rajeshwari/telco-churn-analysis.git
cd telco-churn-analysis

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn plotly scikit-learn jupyter

# 3. Open notebook
jupyter notebook TelcoCustomerChurn.ipynb
```

---

## 📝 CV/Resume Highlights

- Analyzed **7,043 customer records** using Python (Pandas, Seaborn, Scikit-Learn)
- Built **3 ML classification models** (Logistic Regression, Random Forest, Gradient Boosting) achieving ~80% accuracy
- Identified **month-to-month contracts** as top churn driver (42% churn rate)
- Designed interactive **Power BI dashboard** with 5 visualizations and 4 filter slicers
- Delivered **5 prioritized business recommendations** with estimated impact

---

## 👩‍💻 Author

**G. Rajeshwari**  
📧 [GitHub](https://github.com/G-Rajeshwari) | [LinkedIn](https://linkedin.com/in/rajeshwari)

---

*Dataset Source: IBM Sample Data — [Kaggle Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)*
