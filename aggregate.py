#ISM2411 Lab 15
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
if "revenue" not in df.columns:
    df["revenue"] = df["unit_price"] * df["quantity_sold"]

#Exercise 1: Revenue by region
#Business question: Which region drives the most revenue?
by_region = (df.groupby("region")["revenue"].sum()
               .reset_index()
               .sort_values("revenue", ascending=False))

plt.figure(figsize=(8, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

top = by_region.iloc[0]
print(f"Exercise 1: {top['region']} is the top region with ${top['revenue']:,.0f} in revenue.")

# Exercise 2: Monthly revenue trend
# Business question: How does revenue trend by month?
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#60a5fa", linewidth=2)
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

avg_month = monthly["revenue"].mean()
peak = monthly.loc[monthly["revenue"].idxmax()]
pct_above = (peak["revenue"] / avg_month - 1) * 100
print(f"Exercise 2: Month {int(peak['month'])} was the peak at ${peak['revenue']:,.0f}, "
      f"{pct_above:.1f}% above the monthly average of ${avg_month:,.0f}.")