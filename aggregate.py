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
#Chart used was a bar chart for comparing different categories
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
#Chart used was a line chart for showing change over time.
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

# Exercise 3: Order size distribution
# Business question: What does the order size distribution look like?
#Chart used was a histogram to show distrubution.
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, kde=True, color="#34d399")
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Exercise 3: Median order is ${median_order:,.2f}")
print(f"Exercise 3: Mean order is ${mean_order:,.2f}")

#Interpratation: This distrubution looks to be right skewed, most of the orders are in a lower revenue range.
#There are a couple big orders which move the tail of the graph to the right, and the mean is above the median.
#An analyst should report his findings on the median to match the typical order number.

# Exercise 4: My own business question
# Business question: Which 5 product categories bring in the most revenue?
#Chart choice: horizontal bar chart. Product categories are individual groups
# being compared by size, and horizontal bars keep everything organized and readable.
top5 = (df.groupby("product_category")["revenue"].sum()
          .sort_values(ascending=False)
          .head(5)
          .reset_index()
          .sort_values("revenue"))

plt.figure(figsize=(9, 5))
plt.barh(top5["product_category"], top5["revenue"], color="#a78bfa")
plt.title("Top 5 Product Categories by Revenue", fontsize=14, fontweight="bold")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

best = top5.iloc[-1]
share = best["revenue"] / df["revenue"].sum() * 100
print(f"Exercise 4: {best['product_category']} leads with ${best['revenue']:,.0f}, "
      f"{share:.1f}% of total revenue.")
#Exercise 5: Seaborn version
# I changed the Exercise 3 chart above from plt.hist to sns.histplot.
#Seaborn vs. matplotlib: Seaborn's histplot draws an easy to view KDE curve over
# the bars with one argument (kde=True), which makes the right-skewed shape easier to see.
# Doing the same thing in matpltlib takes more code.

# Exercise 6: Multiple aggregations
# Business question: How do total revenue and order count compare by region?
region_summary = (df.groupby("region")
                    .agg(total_revenue=("revenue", "sum"),
                         order_count=("revenue", "count"))
                    .reset_index())
region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print(region_summary)

most_orders = region_summary.loc[region_summary["order_count"].idxmax(), "region"]
highest_aov = region_summary.loc[region_summary["avg_order_value"].idxmax(), "region"]
print(f"Exercise 6: {most_orders} has the most orders; {highest_aov} has the highest average order value.")

#Exercise 6: South region has the most orders. North region has the highest average order value.

#REFLECTION
#1. I would say so yes someone who has never seen the dataset could state the key finding in 10 seconds. The charts are organized and it shows a clear a purpose in all of them. The only chart that would be pretty hard to understand would be the histogram because a lot of the orders are concentrated in the first couple bars. I could change each title and label to make it easier to understand.
#2.Exercise 1: The south region made 605,455$ in revenue, and i 28.6% above average region revenue at 470,759$.
#2.Exercise 2: Month 12 had the highest peak in revenue at 199,684$, which is 26.5% above the monthly average of 157,883$.
#2.Exercise 3: The median order value is 144.99$ and the mean is 409.32, which means the data is right-skewed so the median is more representative of the average order.
#3. The setup was probably the hardest part because I have never used seaborn. I need to practice using seaborn more because it is less time consuming.