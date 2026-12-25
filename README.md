# Support Ticket & SLA Analytics

**Goal:** Measure ticket resolution against SLA targets.

**Data:** `tickets.csv`, 1,500 tickets created in 2025. SLA targets: Critical 4h, High 8h, Medium 24h, Low 72h. The data is synthetic, and its patterns were built into the generator, so the findings are for practice only.


## Dashboard

![Dashboard](dashboard.png)

Built with Python (Matplotlib) by `dashboard.py`.

## Run it on your PC
You need [Python 3.10 or newer](https://www.python.org/downloads/) (on Windows, tick **Add python.exe to PATH**). SQL runs in SQLite, which comes with Python.

Click **Code > Download ZIP** (or Fork, then `git clone`), unzip, open a terminal in that folder and run:

**Windows**
```
py -m pip install -r requirements.txt
py analysis.py
```

**Mac / Linux**
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python analysis.py
```

The run validates the data, prints the SQL results and saves an Excel report.
Rebuild the dashboard with `py dashboard.py` and run the tests with `py -m unittest discover -s tests` (Mac / Linux: use `python`).

## How it works
CSV -> data quality checks -> star schema in SQLite -> SQL analysis -> statistics -> Excel report

| Technique | Where |
|---|---|
| Star schema and view | `sql/schema.sql` |
| team ranking, running total, moving average, LAG, ROW_NUMBER, pivot | `sql/queries.sql` |
| Validation, permutation test, Excel export with chart | `analysis.py` |
| Unit tests | `tests/test_analysis.py` |
| Dashboard image | `dashboard.py`, `style.py` |

`generate_data.py` recreates the synthetic data (optional).

## Findings
- 88.8% of tickets are resolved; 168 are pending.
- 66.8% of resolved tickets met SLA.
- CSAT is 3.97 when SLA is met and 2.57 when missed; the gap is statistically significant (p < 0.001).
- Network has the lowest SLA compliance (63.5%). Team differences were not significance-tested.

## Power BI dashboard (to be built)
Load the CSV with **Get data > Text/CSV**, then add:
- `Tickets = COUNTROWS(tickets)`
- `Backlog = CALCULATE([Tickets], tickets[status] <> "Resolved")`
- `SLA Met % = DIVIDE(COUNTROWS(FILTER(tickets, tickets[status] = "Resolved" && tickets[resolution_hours] <= tickets[sla_hours])), CALCULATE([Tickets], tickets[status] = "Resolved"))`
- `Avg CSAT = AVERAGE(tickets[csat])`
- KPI cards, SLA by team, tickets by priority, team slicer.
