import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pandas as pd
from common import bar_chart, run_sql

df = pd.read_csv(HERE / "tickets.csv")
print(f"Rows: {len(df)} | Duplicate IDs: {df.ticket_id.duplicated().sum()}")

resolved = df[df.status == "Resolved"].copy()
resolved["sla_met"] = resolved.resolution_hours <= resolved.sla_hours

print("\n== KPIs ==")
print(f"Total tickets: {len(df):,}")
print(f"Resolution rate: {len(resolved) / len(df):.1%}")
print(f"Pending backlog: {len(df) - len(resolved):,}")
print(f"SLA compliance (resolved tickets): {resolved.sla_met.mean():.1%}")
print(f"Average CSAT (1-5): {resolved.csat.mean():.2f}")
print(f"CSAT when SLA met: {resolved[resolved.sla_met].csat.mean():.2f}")
print(f"CSAT when SLA missed: {resolved[~resolved.sla_met].csat.mean():.2f}")

run_sql(df, "tickets", HERE / "queries.sql")

charts = HERE / "charts"
bar_chart(resolved.groupby("team").sla_met.mean() * 100, "SLA compliance by team", "% of resolved tickets", charts / "sla_by_team.png")
order = ["Critical", "High", "Medium", "Low"]
bar_chart(df.priority.value_counts().reindex(order), "Tickets by priority", "Tickets", charts / "tickets_by_priority.png")
