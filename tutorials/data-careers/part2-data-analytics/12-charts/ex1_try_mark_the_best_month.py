# Data Careers with Python, lesson 12: Charts with Matplotlib: choosing the right chart and keeping it honest
# Example 1, try this change: Mark the best month.
# Learn it step by step on https://learningquiz.in

import matplotlib
matplotlib.use("Agg")  # draw to files, no window needed
import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
revenue = [120, 135, 128, 150, 162, 171]
regions, by_region = ["North", "South", "East"], [310, 280, 365]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.plot(months, revenue, marker="o")
ax1.set(title="Monthly revenue", xlabel="Month", ylabel="Revenue (USD thousands)")
ax2.bar(regions, by_region)
ax2.set(title="Revenue by region, H1", xlabel="Region", ylabel="Revenue (USD thousands)")
ax2.set_ylim(bottom=0)
ax1.annotate("best month", xy=(5, 171), xytext=(2.6, 168), arrowprops=dict(arrowstyle="->"))
fig.tight_layout()
fig.savefig("revenue.png", dpi=150)
