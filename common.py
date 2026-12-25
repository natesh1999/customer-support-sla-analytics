"""Shared helpers: load a CSV into SQLite, run queries.sql, save charts."""
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # save charts to files; no display window needed
import matplotlib.pyplot as plt
import pandas as pd


def run_sql(df, table, sql_file):
    """Run every query in sql_file against df. Each query starts with a '-- title' line."""
    con = sqlite3.connect(":memory:")
    df.to_sql(table, con, index=False)
    for statement in Path(sql_file).read_text(encoding="utf-8").split(";"):
        statement = statement.strip()
        if not statement:
            continue
        title = statement.splitlines()[0].lstrip("- ")
        print(f"\n== SQL: {title} ==")
        print(pd.read_sql_query(statement, con).to_string(index=False))
    con.close()


def bar_chart(series, title, ylabel, path, kind="bar"):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    extra = {"marker": "o"} if kind == "line" else {}
    series.plot(kind=kind, ax=ax, color="#16324F", **extra)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.set_xlabel("")
    if kind == "line":
        ax.set_ylim(bottom=0)
    fig.tight_layout()
    path.parent.mkdir(exist_ok=True)
    fig.savefig(path, dpi=110)
    plt.close(fig)
