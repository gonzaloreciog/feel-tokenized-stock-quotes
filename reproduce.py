'''Reproduce the published summary from Feel.cash's derived differences CSV.

Run with Python 3.9 or later. No account or network access is required.
'''
import csv
import sys
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from statistics import median

DATA = "feel-tokenized-stock-gaps-2026-12.csv"
SAMPLE = {"AAPL", "AMZN", "ANT", "GOOGL", "INTC", "META", "MSFT", "MSTR", "NVDA", "SPCX", "TSLA"}
PERCENTAGES = [
    "gap_1k_pct", "gap_10k_pct", "gap_100k_pct",
    "extra_100k_pct", "gap_100k_without_highest_pct",
]
COLUMNS = ["hour_utc", "ticker", "issuer_count", *PERCENTAGES[:3], "cheapest_changed", *PERCENTAGES[3:]]


def rounded(number, places):
    return str(Decimal(number).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP))


def load(path):
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != COLUMNS:
            raise ValueError("Unexpected columns")
        rows = list(reader)
    seen = set()
    for row in rows:
        hour = datetime.strptime(row["hour_utc"], "%Y-%m-%dT%H:%M:%SZ")
        key = (hour, row["ticker"])
        end_utc = 18 if hour.date().isoformat() == "2026-12-24" else 21
        if not (
            key not in seen and row["ticker"] in SAMPLE
            and "2026-11-30" <= hour.date().isoformat() <= "2026-12-24"
            and hour.weekday() < 5 and 15 <= hour.hour < end_utc
            and hour.minute == hour.second == 0
            and 3 <= int(row["issuer_count"]) <= 6
            and row["cheapest_changed"] in {"0", "1"}
        ):
            raise ValueError(f"Unexpected company or time {key}")
        seen.add(key)
        for k in PERCENTAGES:
            row[k] = Decimal(row[k])
            if not row[k].is_finite() or row[k] < 0:
                raise ValueError(f"Unexpected value for {k} at {key}")
        if (row["extra_100k_pct"] > row["gap_100k_pct"]
                or row["gap_100k_without_highest_pct"] > row["gap_100k_pct"]
                or (row["cheapest_changed"] == "0" and row["extra_100k_pct"] != 0)):
            raise ValueError(f"Unexpected comparison at {key}")
    if {r["ticker"] for r in rows} != SAMPLE:
        raise ValueError("Missing or unexpected ticker")
    return rows


def summary(label, rows):
    changes = sum(int(r["cheapest_changed"]) for r in rows)
    issuer_hours = sum(int(r["issuer_count"]) for r in rows)
    stats = {
        "ticker": label,
        "company_hours": len(rows),
        "issuer_company_hours": issuer_hours,
        "buy_quotes": 3 * issuer_hours,
        "cheapest_changed_count": changes,
        "cheapest_changed_pct": rounded(Decimal(100 * changes) / len(rows), 2),
    }
    for k in PERCENTAGES:
        stats["median_" + k] = rounded(median(r[k] for r in rows), 4)
    return stats


def summarize(rows):
    by_company = [summary(t, [r for r in rows if r["ticker"] == t]) for t in SAMPLE]
    by_company.sort(key=lambda t: (-Decimal(t["median_gap_100k_pct"]), t["ticker"]))
    return by_company + [summary("ALL", rows)]


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name(DATA)
    table = summarize(load(path))
    writer = csv.DictWriter(sys.stdout, fieldnames=table[0].keys(), lineterminator="\n")
    writer.writeheader()
    writer.writerows(table)
