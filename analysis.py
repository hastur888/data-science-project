"""
Data Science Project - Tanzania Poaching Incidents (2005-2015)
Analysis script: temporal trends, seasonality and spatial distribution.

Run:  python analysis.py
Outputs: visualizations/*.png
"""
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data", "poaching_points_cleaned.csv")
OUT = os.path.join(BASE, "visualizations")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 150,
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "axes.axisbelow": True,
})

# ---------------------------------------------------------------- load
df = pd.read_csv(DATA)
df["date_report"] = pd.to_datetime(df["date_report"], format="%m/%d/%Y %I:%M:%S %p")
df["created_date"] = pd.to_datetime(df["created_date"], format="%Y/%m/%d %I:%M:%S %p")
df["year"] = df["date_report"].dt.year
df["month"] = df["date_report"].dt.month
df["delay_days"] = (df["created_date"] - df["date_report"]).dt.days

print("Rows:", len(df))
print("Period:", df["date_report"].min().date(), "->", df["date_report"].max().date())
print("Median reporting delay (days):", df["delay_days"].median())

# ------------------------------------------------- 1. incidents by year
counts = df["year"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(9, 5))
colors = ["#c0392b" if v >= 40 else "#5b8db8" for v in counts.values]
ax.bar(counts.index.astype(str), counts.values, color=colors, width=0.65)
for x, v in zip(range(len(counts)), counts.values):
    ax.text(x, v + 0.7, str(v), ha="center", fontsize=9)
ax.set_title("Reported poaching incidents in Tanzania by year (2005-2015)",
             fontsize=13, fontweight="bold")
ax.set_xlabel("Year")
ax.set_ylabel("Number of incidents")
ax.set_ylim(0, counts.max() * 1.18)
ax.annotate("Two peaks:\n2012 and 2015", xy=(7, counts.loc[2012] * 0.55),
            xytext=(4.3, counts.max() * 0.66), fontsize=9, color="#c0392b",
            arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.2))
fig.text(0.01, -0.02, "Source: poaching_points_cleaned.csv (268 records)",
         fontsize=8, color="#666666")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "incidents_by_year.png"), bbox_inches="tight")
plt.close(fig)

# ------------------------------------------------- 2. monthly seasonality
month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
monthly = df["month"].value_counts().reindex(range(1, 13), fill_value=0)
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(month_names, monthly.values, marker="o", color="#2c7a4b", linewidth=2)
ax.fill_between(month_names, monthly.values, color="#2c7a4b", alpha=0.15)
ax.set_title("Seasonality of reported poaching incidents (all years combined)",
             fontsize=13, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Number of incidents")
ax.annotate("January peak", xy=(0, monthly.loc[1]),
            xytext=(1.6, monthly.max() * 1.04), fontsize=9, color="#2c7a4b",
            arrowprops=dict(arrowstyle="->", color="#2c7a4b", lw=1.2))
ax.annotate("Secondary peak\n(Jul-Aug)", xy=(7, monthly.loc[8]),
            xytext=(8.3, monthly.max() * 0.72), fontsize=9, color="#2c7a4b",
            arrowprops=dict(arrowstyle="->", color="#2c7a4b", lw=1.2))
ax.annotate("Oct-Nov trough", xy=(10, monthly.loc[11]),
            xytext=(7.4, monthly.max() * 0.22), fontsize=9, color="#2c7a4b",
            arrowprops=dict(arrowstyle="->", color="#2c7a4b", lw=1.2))
ax.set_ylim(0, monthly.max() * 1.22)
fig.text(0.01, -0.02, "Source: poaching_points_cleaned.csv (268 records)",
         fontsize=8, color="#666666")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "monthly_pattern.png"), bbox_inches="tight")
plt.close(fig)

# ------------------------------------------------- 3. spatial distribution
fig, ax = plt.subplots(figsize=(8, 8))
hb = ax.hexbin(df["lon"], df["lat"], gridsize=22, cmap="inferno_r", mincnt=1)
ax.scatter(df["lon"], df["lat"], s=6, color="#1f3b57", alpha=0.45, linewidths=0)
cb = fig.colorbar(hb, ax=ax, shrink=0.8)
cb.set_label("Incidents per cell")
ax.set_title("Spatial distribution of poaching incidents in Tanzania",
             fontsize=13, fontweight="bold")
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.grid(alpha=0.15)
fig.text(0.01, -0.01, "Source: poaching_points_cleaned.csv (268 records)",
         fontsize=8, color="#666666")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "spatial_distribution.png"), bbox_inches="tight")
plt.close(fig)

print("Saved visualizations to", OUT)
