# =============================================================
# Supply Chain & Operations Research Intelligence Dashboard
# Pre-Analysis & Statistical Validation Script
# Author: Thushani Jayasena
# University of Peradeniya, Sri Lanka
# Date: June 2026
# =============================================================

import pandas as pd
import numpy as np
from scipy import stats

# =============================================================
# 1. LOAD DATA
# =============================================================

df = pd.read_csv('Global_Superstore2.csv', encoding='cp1252')

# Parse dates
df['Order Date'] = pd.to_datetime(
    df['Order Date'], dayfirst=True, format='mixed')
df['Ship Date'] = pd.to_datetime(
    df['Ship Date'], dayfirst=True, format='mixed')

# Feature engineering
df['Ship Days'] = (df['Ship Date'] - df['Order Date']).dt.days
df['Profit Margin'] = df['Profit'] / df['Sales']
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

print("=" * 55)
print("DATASET OVERVIEW")
print("=" * 55)
print(f"Total rows:    {len(df):,}")
print(f"Total columns: {len(df.columns)}")
print(f"Date range:    {df['Order Date'].min().date()} "
      f"to {df['Order Date'].max().date()}")
print(f"Markets:       {df['Market'].nunique()}")
print(f"Sub-Categories:{df['Sub-Category'].nunique()}")

# =============================================================
# 2. HYPOTHESIS TESTING — DISCOUNT IMPACT ON MARGIN
# =============================================================

print("\n" + "=" * 55)
print("HYPOTHESIS TEST — DISCOUNT vs PROFIT MARGIN")
print("=" * 55)

no_disc = df[df['Discount'] == 0]['Profit Margin']
with_disc = df[df['Discount'] > 0]['Profit Margin']

t_stat, p_val = stats.ttest_ind(no_disc, with_disc)

cohens_d = (
                   no_disc.mean() - with_disc.mean()
           ) / np.sqrt(
    (no_disc.std() ** 2 + with_disc.std() ** 2) / 2
)

print(f"H0: No difference in margin between"
      f" discounted and non-discounted orders")
print(f"H1: Discounted orders have lower margin")
print(f"\nt-statistic:              {t_stat:.2f}")
print(f"p-value:                  {p_val:.4e}")
print(f"Cohen's d (effect size):  {cohens_d:.4f}")
print(f"\nNo discount avg margin:   {no_disc.mean():.4f}"
      f" ({no_disc.mean() * 100:.2f}%)")
print(f"With discount avg margin: {with_disc.mean():.4f}"
      f" ({with_disc.mean() * 100:.2f}%)")
print(f"Difference:               "
      f"{(no_disc.mean() - with_disc.mean()) * 100:.2f}%")

if p_val < 0.05:
    print(f"\nResult: REJECT H0 — statistically significant"
          f" (p < 0.05)")
if cohens_d > 0.8:
    print(f"Effect: LARGE practical effect (Cohen's d > 0.8)")

# =============================================================
# 3. CORRELATION ANALYSIS
# =============================================================

print("\n" + "=" * 55)
print("CORRELATION ANALYSIS")
print("=" * 55)

corr_discount_margin = df['Discount'].corr(df['Profit Margin'])
corr_discount_profit = df['Discount'].corr(df['Profit'])
corr_sales_profit = df['Sales'].corr(df['Profit'])

print(f"Discount vs Profit Margin: r = {corr_discount_margin:.4f}")
print(f"Discount vs Profit:        r = {corr_discount_profit:.4f}")
print(f"Sales vs Profit:           r = {corr_sales_profit:.4f}")

# =============================================================
# 4. ABC CLASSIFICATION
# =============================================================

print("\n" + "=" * 55)
print("ABC INVENTORY CLASSIFICATION")
print("=" * 55)

sub_cat_sales = df.groupby('Sub-Category')['Sales'].sum() \
    .sort_values(ascending=False)
total_sales = sub_cat_sales.sum()
cum_pct = sub_cat_sales.cumsum() / total_sales

abc_class = []
for pct in cum_pct:
    if pct <= 0.70:
        abc_class.append('A - Critical')
    elif pct <= 0.90:
        abc_class.append('B - Important')
    else:
        abc_class.append('C - Routine')

abc_df = pd.DataFrame({
    'Sub-Category': sub_cat_sales.index,
    'Total Sales': sub_cat_sales.values.round(0),
    'Cumulative %': (cum_pct.values * 100).round(1),
    'ABC Class': abc_class
})

print(abc_df.to_string(index=False))

a_items = abc_df[abc_df['ABC Class'] == 'A - Critical']
print(f"\nClass A items: {len(a_items)} products")
print(f"Class A revenue: ${a_items['Total Sales'].sum():,.0f}"
      f" ({a_items['Total Sales'].sum() / total_sales * 100:.1f}%"
      f" of total)")