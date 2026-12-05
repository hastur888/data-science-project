from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv(Path("automobile-sales.csv"))
groups = data.groupby("Recession")["Automobile_Sales"].agg(["size", "mean"])
print(groups)
fig, ax = plt.subplots(figsize=(7, 3.6), layout="constrained")
bars = ax.barh(["Non-recession", "Recession"], groups["mean"], color=["#246275", "#ab5736"])
ax.bar_label(bars, labels=[f"{v:,.0f}" for v in groups["mean"]], padding=5)
ax.set(xlim=(0, 4500), xlabel="Mean vehicles sold per data row", title="Automobile sales by recession status, 1980–2023")
fig.savefig("sales-by-period.png", dpi=150)
