"""ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up."""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE = Path(__file__).resolve().parent
CHARTS = BASE / "charts"
CHARTS.mkdir(exist_ok=True)
df = pd.read_csv(BASE / "data" / "clean_sales.csv", parse_dates=["order_date"])
df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")

# ========================================
# Q1 — Which region contributes the most revenue?
# ========================================
by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)
fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(data=by_region, x="region", y="revenue", hue="region", palette="Blues_r", legend=False, ax=ax)
ax.set(title="Total Revenue by Region", xlabel="Region", ylabel="Total revenue ($)")
fig.tight_layout()
fig.savefig(CHARTS / "q1_revenue_by_region.png", dpi=160)
plt.close(fig)
top = by_region.iloc[0]
print(f"Q1: {top['region']} led with ${top['revenue']:,.2f} in revenue.")
# Q5: Seaborn's barplot provides convenient color palettes and category spacing,
# compared with manually assigning bars and their positions in matplotlib.

# ========================================
# Q2 — Which month generated peak revenue?
# ========================================
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(monthly.index, monthly.values, marker="o", linewidth=2, color="teal")
ax.set_xticks(range(1, 13))
ax.set(title="Monthly Revenue Trend", xlabel="Month", ylabel="Total revenue ($)")
ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(CHARTS / "q2_monthly_trend.png", dpi=160)
plt.close(fig)
peak = int(monthly.idxmax())
above_average = (monthly.max() / monthly.mean() - 1) * 100
print(f"Q2: Month {peak} generated ${monthly.max():,.2f}, {above_average:.1f}% above the monthly average (${monthly.mean():,.2f}).")

# ========================================
# Q3 — What is the distribution of order sizes?
# ========================================
orders = df["revenue"].dropna()
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(orders, bins=20, color="slateblue", edgecolor="white")
ax.set(title="Order Revenue Distribution", xlabel="Order revenue ($)", ylabel="Number of orders")
fig.tight_layout()
fig.savefig(CHARTS / "q3_order_distribution.png", dpi=160)
plt.close(fig)
mean, median = orders.mean(), orders.median()
skew = orders.skew()
shape = "right-skewed" if skew > 0.5 else ("left-skewed" if skew < -0.5 else "approximately symmetric")
print(f"Q3: Mean order size = ${mean:,.2f}; median = ${median:,.2f}.")
print(f"Q3: The distribution is {shape} (skewness = {skew:.2f}). The median is less affected by extreme orders than the mean.")

# ========================================
# Q4 — Which product category brings in the most revenue?
# Horizontal bars make long category labels readable.
# ========================================
by_category = df.groupby("product_category")["revenue"].sum().sort_values()
fig, ax = plt.subplots(figsize=(9, 6))
ax.barh(by_category.index, by_category.values, color="darkorange")
ax.set(title="Total Revenue by Product Category", xlabel="Total revenue ($)", ylabel="Product category")
fig.tight_layout()
fig.savefig(CHARTS / "q4_custom.png", dpi=160)
plt.close(fig)
print(f"Q4: {by_category.idxmax()} led product categories with ${by_category.max():,.2f} in revenue.")

# ========================================
# Q6 — Which region leads in order count and order value?
# ========================================
summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count"),
)
summary["average_order_value"] = summary["total_revenue"] / summary["order_count"]
print("\nQ6: Regional summary\n", summary.round(2))
print(f"Q6: Most orders — {summary['order_count'].idxmax()} ({summary['order_count'].max():,}).")
print(f"Q6: Highest average order value — {summary['average_order_value'].idxmax()} (${summary['average_order_value'].max():,.2f}).")

# ========================================
# Q7 — Reflection / Self-assessment
# ========================================
# 1. I think the charts are easy to understand because they have clear
#    titles and labels that show what the data means.

# 2. The South had the most revenue at $605,454.95. December was the
#    best month, with revenue 26.5% above average. The average order
#    was $409.32, while the median was $144.99.

# 3. The hardest part was figuring out which charts worked best for
#    each question. This lab helped me better understand how to
#    organize and present data for the capstone.
