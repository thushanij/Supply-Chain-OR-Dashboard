# 🏭 Supply Chain & Operations Research Intelligence Dashboard
### Power BI | Python | DAX | Operations Research | Statistical Analysis

---

## 📌 Project Overview

An enterprise-grade 5-page Power BI dashboard built on the **Global Superstore dataset (51,290 orders, 2011–2014)** integrating real Operations Research methodologies — ABC-XYZ inventory classification, newsvendor model (profit margin as underage/overage cost proxy), EDD scheduling theory, MCDM/SAW risk scoring, and statistical hypothesis testing — to deliver actionable supply chain decision support across 7 global markets.

This project goes beyond standard BI dashboards by embedding quantitative OR methods directly into the analysis, with every finding backed by statistical evidence computed inside Power BI using DAX and validated using Python.

---

## 🖼️ Dashboard Preview

### Page 1 — Executive Command Center
![Executive Dashboard](screenshots/page1_executive_dashboard.png)

### Page 2 — ABC-XYZ Inventory Intelligence
![Inventory Dashboard](screenshots/page2_abc-xyz_inventory.png)

### Page 3 — SLA Scheduling & Logistics Operations
![Logistics Dashboard](screenshots/page3_SLA_Scheduling_and_Logistics_Operations.png)

### Page 4 — Discount & Pricing Analytics
![Pricing Dashboard](screenshots/page4_discount_analytics.png)

### Page 5 — MCDM Risk & Market Intelligence
![MCDM Risk Dashboard](screenshots/page5_MCDM_Risk_and_Market_Intelligence.png)


## 📊 Dashboard Pages

| Page | Title | OR/Statistical Method |
|------|-------|----------------------|
| 1 | Executive Command Center | Rolling 12M sales, KPI monitoring, Geographic analysis |
| 2 | ABC-XYZ Inventory Intelligence | ABC classification, XYZ demand variability (CV), Newsvendor proxy |
| 3 | SLA Scheduling & Logistics Operations | EDD scheduling theory, Weighted tardiness minimisation |
| 4 | Discount & Pricing Analytics | Hypothesis testing, Correlation analysis, Effect size |
| 5 | MCDM Risk & Market Intelligence | SAW risk scoring, Transport efficiency analysis |

---

## 🔍 Key Findings

### 📦 Page 2 — ABC-XYZ Inventory Intelligence

- **6 Class A items** (Phones, Copiers, Chairs, Bookcases, Storage, Appliances) drive **70% of $12.6M revenue** from only 35% of sub-categories
- **Tables** (Class B) records **−8.46% profit margin** despite $757K sales — critical pricing problem
- **C-Routine items** achieve highest average margin at **15.44%** — counterintuitive finding suggesting over-investment in A items
- **XYZ demand variability analysis** using Coefficient of Variation (CV) revealed all 17 sub-categories fall within **Y-Variable class** (CV range 0.628–0.686) — indicating uniformly variable demand across entire portfolio
- Newsvendor model applied using profit margin as a proxy for the critical ratio (Cu/(Cu+Co)) — higher margin products justify higher service levels and inventory investment

### ⏱️ Page 3 — SLA Scheduling & Logistics

- **High-priority orders breach SLA at 51.76%** — exceeding Critical order breach rate of 26.83%
- **Standard Class + High Priority = 100% SLA breach rate** — systemic capacity allocation failure
- Standard Class shipping (60% of volume) averages **exactly 5.0 days** — zero buffer against Medium SLA target
- **Weighted tardiness** (priority weights 4:3:2:1) = 52,321K units — quantifies true operational cost
- Low priority orders achieve **0% breach rate** — 7 day SLA comfortably met

### 💰 Page 4 — Discount & Pricing Analytics

- **Discount–Margin correlation: r = −0.847** (very strong negative relationship)
- Independent samples t-test: **t = 142.61, p < 0.001, Cohen's d = 1.195** (large effect)
- Discounted orders average **−23.57% margin** vs **+26.49%** for non-discounted orders
- Orders with discount **> 40% average −74.13% margin** — deeply loss-making
- **24.5% of all 51,290 orders are loss-making** — primary driver is discount policy
- Estimated profit loss from discounts: **$1.88M**

### 🌍 Page 5 — MCDM Risk & Market Intelligence

- MCDM Simple Additive Weighting (SAW) applied across 7 global markets
- Criteria weights: **Margin Risk 50% | Discount Risk 30% | Logistics Risk 20%**
- **EMEA scores highest risk (60.82)** followed by LATAM (58.24) and APAC (57.76)
- **Canada scores lowest risk (48.55)** with best transport efficiency (9.35)
- All markets fall within **Medium Risk band** — uniform risk distribution suggests portfolio-wide systemic issues rather than market-specific problems

---

## 💡 Business Recommendations

| # | Recommendation | Based On |
|---|---------------|----------|
| 1 | **Eliminate discounts above 40%** — average margin at this band is −74.13% | Page 4 discount band analysis |
| 2 | **Reevaluate Tables product pricing** — only B-class item with negative margin (−8.46%) | Page 2 ABC summary table |
| 3 | **Increase monitoring of EMEA market** — highest MCDM risk score (60.82) | Page 5 MCDM matrix |
| 4 | **Reallocate High-priority orders to First Class shipping** — 100% breach rate on Standard Class | Page 3 SLA table |
| 5 | **Implement periodic review inventory policy for all products** — all sub-categories are Y-Variable class | Page 2 XYZ analysis |
| 6 | **Investigate C-Routine margin advantage** — 15.44% margin despite low sales volume suggests pricing power | Page 2 ABC bar chart |

---

## 🏗️ Project Architecture

```
Global Superstore Dataset (51,290 rows)
              ↓
    Power Query ETL Pipeline
    (cleaning, feature engineering,
     SLA flags, ABC/XYZ columns)
              ↓
      Star Schema Data Model
      (FactOrders + 4 dimensions
       + MeasureTable)
              ↓
       DAX Measures (25+)
       (OR metrics, time intelligence,
        statistical calculations)
              ↓
    5-Page Analytics Dashboard
    (descriptive, diagnostic,
     prescriptive analytics)
              ↓
  Decision Support Insights
  (OR-framed business recommendations)
```

---

## 🛠️ Technical Stack

| Tool | Usage |
|------|-------|
| **Power BI Desktop (May 2026)** | Dashboard development, DAX, data modelling |
| **Power Query (M Language)** | ETL pipeline, data cleaning, feature engineering |
| **DAX** | 25+ measures including time intelligence, OR metrics, statistical calculations |
| **Python** | Pre-analysis EDA, statistical validation |
| **Excel/CSV** | Source data |

---

## 📐 OR Methods Applied

### 1. ABC Inventory Classification
```
Class A → Top 70% revenue  (6 items)  → Continuous review
Class B → 70-90% revenue   (4 items)  → Periodic review
Class C → Bottom 10%       (7 items)  → Minimal stock
```

### 2. XYZ Demand Variability Analysis
```
CV = StdDev(Quantity) / Mean(Quantity)

X → CV < 0.5   Stable demand
Y → CV 0.5-1.0 Variable demand  ← All 17 products
Z → CV > 1.0   Erratic demand

Finding: CV range 0.628-0.686
→ Portfolio-wide periodic review recommended
```

### 3. Newsvendor Model (Profit Margin Proxy)
```
Note: Profit margin used as a proxy for the
newsvendor critical ratio CR = Cu/(Cu+Co)
where Cu = underage cost, Co = overage cost.

Higher margin → higher CR → higher service level justified
Lower/negative margin → conservative inventory justified

Example:
Copiers  (+17.13%) → higher service level justified
Tables   (−8.46%)  → minimal inventory justified
```

### 4. EDD Scheduling & Weighted Tardiness
```
SLA Targets (EDD):
Critical → ≤ 2 days  (breach: 26.83%)
High     → ≤ 3 days  (breach: 51.76%)
Medium   → ≤ 5 days  (breach: 23.40%)
Low      → ≤ 7 days  (breach:  0.00%)

Weighted Tardiness = Σ[w × max(0, Ship Days − SLA)]
Weights: Critical=4, High=3, Medium=2, Low=1
```

### 5. MCDM Simple Additive Weighting (SAW)
```
MCDM Risk Score =
  (0.50 × Normalized Margin Risk) +
  (0.30 × Normalized Discount Risk) +
  (0.20 × Normalized Logistics Risk)

Weight justification:
  50% Margin → most directly affects firm survival
  30% Discount → strongest predictor (r = -0.847)
  20% Logistics → affects customer retention

Thresholds:
  High Risk   ≥ 65
  Medium Risk  35-64
  Low Risk    < 35
```

---

## 📁 Data Model — Star Schema

```
              DimDate
                 │
DimCustomer ─────┤
                 ├──── FactOrders ────── DimProduct
DimRegion ───────┘         │
                      MeasureTable
```

### Engineered Columns
| Column | Formula | Purpose |
|--------|---------|---------|
| Ship Days | Ship Date − Order Date | Lead time |
| Profit Margin | Profit / Sales | Profitability |
| SLA Target Days | Based on Order Priority | Scheduling |
| SLA Breach Flag | Ship Days > SLA Target | KPI |
| ABC Class | Cumulative sales % | Inventory |
| Demand CV | StdDev/Mean of Quantity | Variability |
| XYZ Class | Based on CV thresholds | Variability |
| Discount Band | Grouped discount ranges | Pricing |
| Market Profit Category | Aggregate profit by country | Geography |

---

## 📋 Key DAX Measures

```dax
-- OR Analytics
MCDM Risk Score =
(0.50 * [Normalized Margin Risk])
+ (0.30 * [Normalized Discount Risk])
+ (0.20 * [Normalized Logistics Risk])

Weighted Tardiness =
SUMX(FactOrders,
    VAR w = SWITCH(FactOrders[Order Priority],
        "Critical", 4, "High", 3, "Medium", 2, 1)
    VAR tardiness = MAX(0, FactOrders[Ship Days]
        - FactOrders[SLA Target Days])
    RETURN w * tardiness)

Demand CV =
VAR MeanQty = AVERAGE(FactOrders[Quantity])
VAR StdQty = STDEV.P(FactOrders[Quantity])
RETURN DIVIDE(StdQty, MeanQty, 0)

-- Statistical Measures
T Statistic =
VAR n1 = CALCULATE(COUNTROWS(FactOrders), FactOrders[Discount]=0)
VAR n2 = CALCULATE(COUNTROWS(FactOrders), FactOrders[Discount]>0)
VAR s1 = CALCULATE(STDEV.P(FactOrders[Profit Margin]), FactOrders[Discount]=0)
VAR s2 = CALCULATE(STDEV.P(FactOrders[Profit Margin]), FactOrders[Discount]>0)
RETURN DIVIDE(
    [No Discount Avg Margin] - [With Discount Avg Margin],
    SQRT(DIVIDE(s1^2,n1) + DIVIDE(s2^2,n2)), 0)

-- Time Intelligence
Rolling 12M Sales =
CALCULATE([Total Sales],
    DATESINPERIOD(DimDate[Date], MAX(DimDate[Date]), -12, MONTH))
```

---

## 🐍 Python Validation

```python
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_excel('data/Global_Superstore2.xlsx')
df['Profit Margin'] = df['Profit'] / df['Sales']

# Hypothesis test — discount vs margin
no_disc   = df[df['Discount'] == 0]['Profit Margin']
with_disc = df[df['Discount'] > 0]['Profit Margin']
t_stat, p_val = stats.ttest_ind(no_disc, with_disc)
cohens_d = (no_disc.mean() - with_disc.mean()) / np.sqrt(
    (no_disc.std()**2 + with_disc.std()**2) / 2)

# Results (validated against DAX measures)
# t = 142.61, p < 0.001
# Cohen's d = 1.195
# No discount mean margin:   +26.49%
# With discount mean margin: -23.57%
# Discount-Margin correlation: r = -0.847
```

---

## 📈 Dataset Information

| Attribute | Value |
|-----------|-------|
| Source | Global Superstore (Kaggle) |
| Rows | 51,290 orders |
| Columns | 24 features |
| Time Period | January 2011 – December 2014 |
| Markets | US, EU, APAC, LATAM, EMEA, Africa, Canada |
| Categories | Furniture, Office Supplies, Technology |
| Sub-Categories | 17 product sub-categories |

---

## 💼 Skills Demonstrated

| Domain | Skill |
|--------|-------|
| **Operations Research** | ABC-XYZ Classification, Newsvendor Model, EDD Scheduling, Weighted Tardiness, MCDM/SAW |
| **Statistics** | Hypothesis Testing, Effect Size (Cohen's d), Correlation, CV Analysis |
| **Business Intelligence** | Power BI, DAX, Power Query, Star Schema, Time Intelligence |
| **Data Engineering** | ETL Pipeline, Feature Engineering, Data Cleaning |
| **Programming** | Python, Pandas, NumPy, SciPy |
| **Decision Support** | OR-framed recommendations, Business impact quantification |

---

## 🚀 How to Run

```
1. Clone this repository
2. Place Global_Superstore2.csv in /data folder
3. Run python_analysis/eda.py for validation
4. Open powerbi/supply_chain_or_dashboard.pbix
5. Update data source path if needed
6. All 5 pages load automatically
```

---

## 👤 Author

**Thushani Jayasena**
Statistics & Operations Research Undergraduate
University of Peradeniya, Sri Lanka

🔗 [LinkedIn](https:www.linkedin.com/in/pmthushanijayasena)
🐙 [GitHub](https://github.com/thushanij)

---

*Built with Power BI Desktop | Python | Operations Research Methodology | June 2026*
