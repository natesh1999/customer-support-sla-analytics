"""Builds dashboard.png from tickets.csv:  python dashboard.py"""
from pathlib import Path

import pandas as pd

from style import BG, BLUE, axes, card, combo, donut, insights, page

HERE = Path(__file__).resolve().parent
df = pd.read_csv(HERE / "tickets.csv")
done = df[df.status == "Resolved"].assign(met=lambda d: d.resolution_hours <= d.sla_hours)

total, rate, sla, csat = len(df), len(done) / len(df), done.met.mean(), done.csat.mean()
monthly = df.groupby(pd.to_datetime(df.created_at).dt.month).size()
priority = df.priority.value_counts().reindex(["Critical", "High", "Medium", "Low"])
teams = df.team.value_counts().sort_values()
team_sla = done.groupby("team").met.mean() * 100
team_resolved = done.team.value_counts().reindex(team_sla.index)
met_csat, missed_csat = done[done.met].csat.mean(), done[~done.met].csat.mean()

fig = page("Support Ticket & SLA Analysis", "Volume, SLA and Satisfaction Insights | 2025 | Synthetic practice data", [
    ("Total Tickets", f"{total:,}", f"{total - len(done)} still pending", "bars"),
    ("Resolution Rate", f"{rate:.1%}", f"{len(done):,} resolved", "check"),
    ("SLA Met", f"{sla:.1%}", "of resolved tickets", "%"),
    ("Average CSAT", f"{csat:.2f}", "out of 5", "star")])

card(fig, 0.025, 0.405, 0.555, 0.35, "Monthly Ticket Trend")
ax = axes(fig, 0.065, 0.445, 0.495, 0.245)
ax.plot(monthly.index, monthly.values, color=BLUE, marker="o", linewidth=2.5)
ax.fill_between(monthly.index, monthly.values, color=BLUE, alpha=0.2)
ax.set_ylim(0, monthly.max() * 1.3)
ax.set_xticks(range(1, 13), "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())
for month, count in monthly.items():
    ax.annotate(str(count), (month, count), xytext=(0, 9), textcoords="offset points", ha="center")

card(fig, 0.59, 0.405, 0.385, 0.35, "Tickets by Priority")
donut(fig, priority, [f"{n}  {v} ({v / total:.1%})" for n, v in priority.items()], f"{total:,}\nTickets")

card(fig, 0.025, 0.025, 0.32, 0.36, "Tickets by Team")
ax = axes(fig, 0.105, 0.075, 0.21, 0.25)
drawn = ax.barh(teams.index, teams.values, color=BLUE)
ax.bar_label(drawn, padding=4)
ax.set_xlim(0, teams.max() * 1.2)
ax.set_xlabel("Tickets")

card(fig, 0.355, 0.025, 0.32, 0.36, "Resolved Tickets and SLA by Team")
combo(fig, [n.replace(" Support", "").replace("Applications", "Apps") for n in team_sla.index],
      team_resolved.values, team_sla.values, "Resolved", "SLA met")

insights(fig, [
    f"{sla:.1%} of resolved tickets\nmet their SLA.",
    f"CSAT is {met_csat:.2f} when SLA is met\nand {missed_csat:.2f} when missed.",
    f"{team_sla.idxmin()} has the lowest\nSLA compliance ({team_sla.min():.1f}%).",
    f"{priority.idxmax()} is the largest priority\n({priority.max() / total:.1%} of tickets)."])

fig.savefig(HERE / "dashboard.png", dpi=110, facecolor=BG)
print("Saved dashboard.png")
