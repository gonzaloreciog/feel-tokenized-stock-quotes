"""Check how composition affects the Sunday-minus-Friday comparison.

Run in this directory with Python 3.9 or later. Each row on stdout describes
one subset of the 198 possible company, hour and weekend groups. The output
also includes the within-group contrast between $100,000 and $1,000 when all
three amounts use exactly the same issuers on all three days.
"""
import csv
from decimal import Decimal
from statistics import median
import sys

from reproduce import DATA, FRIDAYS, SIZES, validate


def delta(row, prefix):
    return Decimal(row[prefix + "sunday_gap_pct"]) - Decimal(row[prefix + "friday_gap_pct"])


def write(writer, label, size, panel, n, diffs):
    if not diffs:
        return
    writer.writerow([label, size, panel, n, len(diffs), f"{median(diffs):.6f}",
                     sum(x > 0 for x in diffs), sum(x < 0 for x in diffs),
                     sum(x == 0 for x in diffs)])


def main():
    with DATA.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    validate(rows)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["group", "comparison_usd", "panel", "issuer_count", "observations",
                     "median_change_pp", "positive", "negative", "unchanged"])
    for label in ("ALL", *FRIDAYS):
        subset = [r for r in rows if label == "ALL" or r["friday_hour_utc"].startswith(label)]
        for n in ("ALL", "3", "4", "5", "6"):
            for prefix in ("", "common_"):
                eligible = [r for r in subset if r[prefix + "issuer_count"] and
                            n in ("ALL", r[prefix + "issuer_count"])]
                for size in SIZES:
                    diffs = [delta(r, prefix) for r in eligible if int(r["order_usd"]) == size]
                    write(writer, label, str(size), "common" if prefix else "by_size", n, diffs)
                if prefix:
                    groups = {}
                    for row in eligible:
                        key = (row["friday_hour_utc"], row["ticker"])
                        groups.setdefault(key, {})[int(row["order_usd"])] = delta(row, prefix)
                    contrasts = [g[100000] - g[1000] for g in groups.values()]
                    write(writer, label, "100000 minus 1000", "common", n, contrasts)


if __name__ == "__main__":
    main()
