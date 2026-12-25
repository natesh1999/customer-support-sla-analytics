"""Builds dashboard.png:  python dashboard.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
BLUE = "#16324F"
df = pd.read_csv(HERE / "tickets.csv")
fig, ax = plt.subplots(2, 2, figsize=(14, 9))
done = df[df.status == "Resolved"].assign(met=lambda d: d.resolution_hours <= d.sla_hours)
fig.suptitle(f"Support Ticket & SLA Dashboard (synthetic data)\n{len(df):,} tickets | {len(done) / len(df):.1%} resolved | {done.met.mean():.1%} SLA met | CSAT {done.csat.mean():.2f}", fontsize=15)
(done.groupby("team").met.mean() * 100).plot.bar(ax=ax[0, 0], color=BLUE, title="SLA compliance by team (%)")
df.priority.value_counts().reindex(["Critical", "High", "Medium", "Low"]).plot.bar(ax=ax[0, 1], color=BLUE, title="Tickets by priority")
monthly = df.groupby(df.created_at.str[5:7]).size()
monthly.plot(ax=ax[1, 0], color=BLUE, marker="o", title="Tickets by month (2025)", ylim=(0, monthly.max() * 1.2))
done.groupby(done.met.map({True: "SLA met", False: "SLA missed"})).csat.mean().plot.bar(ax=ax[1, 1], color=BLUE, title="Average CSAT (1-5)")
for a in ax.flat:
    a.set_xlabel("")
    a.tick_params(axis="x", rotation=0)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(rect=(0, 0, 1, 0.93), h_pad=3)
fig.savefig(HERE / "dashboard.png", dpi=110)
print("Saved dashboard.png")
