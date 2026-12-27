"""Reproduce the Friday, Saturday and Sunday tables from the published CSV.

Run with Python 3.9 or later. No third-party packages, network, or API keys.
Percent values in the data are already in percent. Paired differences are
in percentage points (pp). Blank cells mean the comparison was unavailable.
"""
import csv
from decimal import Decimal
from itertools import product
from pathlib import Path
from statistics import median
import sys

DATA = Path(__file__).with_name("feel-weekend-stock-quotes-2026-12.csv")
SYMBOLS = "AAPL AMZN ANT GOOGL INTC META MSFT MSTR NVDA SPCX TSLA".split()
DAYS = ("friday", "saturday", "sunday")
FRIDAYS = ("2026-12-04", "2026-12-11", "2026-12-18")
SIZES = (1000, 10000, 100000)


def triplet(row, prefix, suffix):
    return [Decimal(row[prefix + day + suffix]) for day in DAYS]


def validate(rows):
    expected = {(f"{day}T{h:02d}:00:00Z", ticker, order)
                for day, h, ticker, order in product(FRIDAYS, range(15, 21), SYMBOLS, SIZES)}
    common_counts = {}
    for row in rows:
        key = (row["friday_hour_utc"], row["ticker"], int(row["order_usd"]))
        if key not in expected:
            raise ValueError(f"Duplicate or unexpected key {key}")
        expected.remove(key)
        for prefix in ("", "common_"):
            count = row[prefix + "issuer_count"]
            fields = [row[prefix + d + s] for d in DAYS
                      for s in ("_gap_pct", "_gap_ex_high_pct")]
            if not count:
                if any(fields):
                    raise ValueError(f"Gap without issuer count at {key}")
                continue
            if int(count) not in range(3, 7) or not all(fields):
                raise ValueError(f"Invalid panel at {key}")
            gaps = triplet(row, prefix, "_gap_pct")
            trimmed = triplet(row, prefix, "_gap_ex_high_pct")
            if not all(0 <= t <= g for t, g in zip(trimmed, gaps)):
                raise ValueError(f"Invalid trimmed gap at {key}")
        common = int(row["common_issuer_count"] or 0)
        if common > int(row["issuer_count"] or 0):
            raise ValueError(f"Common panel larger than main panel at {key}")
        if common_counts.setdefault(key[:2], common) != common:
            raise ValueError(f"Common issuer count differs across sizes at {key}")
    if expected:
        raise ValueError(f"Missing {len(expected)} rows")


def summarize(group, rows, order, prefix, suffix):
    selected = [r for r in rows if int(r["order_usd"]) == order and r[prefix + "issuer_count"]]
    if not selected:
        raise ValueError(f"No data for {group} at {order}")
    triples = [triplet(r, prefix, suffix) for r in selected]
    friday, saturday, sunday = [median(column) for column in zip(*triples)]
    paired = [u - f for f, _, u in triples]
    return [
        group, order, "common" if prefix else "by_size",
        "drop_highest" if suffix.endswith("ex_high_pct") else "full",
        len(rows) // len(SIZES), len(triples),
        sum(int(r[prefix + "issuer_count"]) for r in selected),
        *(f"{v:.6f}" for v in (friday, saturday, sunday, sunday - friday, median(paired))),
        sum(x > 0 for x in paired), sum(x < 0 for x in paired), sum(x == 0 for x in paired),
    ]


def main():
    with DATA.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    validate(rows)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "group", "order_usd", "panel", "range", "possible", "observed",
        "matched_issuer_triplets", "friday_median_pct", "saturday_median_pct",
        "sunday_median_pct", "difference_of_medians_pp", "median_paired_change_pp",
        "wider_sunday", "narrower_sunday", "unchanged_sunday",
    ])
    groups = [("ALL", rows)]
    groups += [(d, [r for r in rows if r["friday_hour_utc"].startswith(d)]) for d in FRIDAYS]
    groups += [(t, [r for r in rows if r["ticker"] == t]) for t in SYMBOLS]
    for label, obs in groups:
        for prefix, suffix, order in product(
            ("", "common_"), ("_gap_pct", "_gap_ex_high_pct"), SIZES
        ):
            writer.writerow(summarize(label, obs, order, prefix, suffix))


if __name__ == "__main__":
    main()
