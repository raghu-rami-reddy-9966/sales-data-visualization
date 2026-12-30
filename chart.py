"""Matplotlib basics: bar and line charts of monthly sales.

Run:
    python chart.py
"""

import matplotlib.pyplot as plt
import pandas as pd

data = {
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales": [12000, 15000, 13000, 18000, 21000, 19000],
}
df = pd.DataFrame(data)
print(df)

# Bar chart: compare sales by month
plt.figure(figsize=(8, 5))
plt.bar(df["month"], df["sales"], color="steelblue")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar_chart.png")
plt.show()

# Line chart: show the sales trend
plt.figure(figsize=(8, 5))
plt.plot(df["month"], df["sales"], marker="o", color="green")
plt.title("Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("sales_line_chart.png")
plt.show()
