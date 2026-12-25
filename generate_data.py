"""Recreates the synthetic dataset. The CSV file is already included,
so you only need this if you want to change the data."""
import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def save(path, header, rows):
    with open(ROOT / path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def tickets():
    random.seed(21)
    sla = {"Critical": 4, "High": 8, "Medium": 24, "Low": 72}
    rows = []
    for i in range(1, 1501):
        created = datetime(2025, 1, 1) + timedelta(hours=random.randint(0, 8759))
        team = random.choice(["L1 Support", "L2 Support", "Applications", "Network"])
        priority = random.choices(list(sla), [8, 20, 45, 27])[0]
        status = random.choices(["Resolved", "Open", "In Progress"], [88, 5, 7])[0]
        resolved, hours, csat = "", "", ""
        if status == "Resolved":
            hours = round(sla[priority] * random.uniform(0.2, 1.35), 1)
            resolved = (created + timedelta(hours=hours)).isoformat(sep=" ", timespec="minutes")
            met = hours <= sla[priority]
            csat = random.choices([1, 2, 3, 4, 5], [3, 7, 15, 40, 35] if met else [20, 30, 25, 18, 7])[0]
        rows.append([f"TKT{i:05d}", created.isoformat(sep=" ", timespec="minutes"), resolved,
                     team, priority, status, sla[priority], hours, csat])
    save("tickets.csv",
         ["ticket_id", "created_at", "resolved_at", "team", "priority", "status",
          "sla_hours", "resolution_hours", "csat"], rows)


if __name__ == "__main__":
    tickets()
    print("Dataset created.")
