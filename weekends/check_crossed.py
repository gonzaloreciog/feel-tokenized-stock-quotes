"""Reproduce the check that drops tokens with a large crossed quote.

The supplement contains derived changes for the five affected groups.
It does not contain underlying sell or buy price histories.
"""
import csv
from decimal import Decimal
from statistics import median

from reproduce import DATA, SIZES, validate


def key(row):
    return row["friday_hour_utc"], row["ticker"], int(row["order_usd"])


def main():
    with DATA.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    validate(rows)
    with DATA.with_name("crossed-quote-check.csv").open(encoding="utf-8", newline="") as stream:
        flagged = list(csv.DictReader(stream))
    changes = {key(r): r for r in flagged}
    if len(changes) != len(flagged):
        raise ValueError("Duplicate exclusion")
    for size in SIZES:
        diffs = []
        removed = 0
        for row in rows:
            if key(row)[2] != size or not row["issuer_count"]:
                continue
            delta = Decimal(row["sunday_gap_pct"]) - Decimal(row["friday_gap_pct"])
            revised = changes.pop(key(row), None)
            if revised:
                if delta != Decimal(revised["initial_change_pp"]):
                    raise ValueError("The original change does not match the main CSV")
                if revised["issuer_count"] != row["issuer_count"]:
                    raise ValueError("Issuer count mismatch")
                if not 3 <= int(revised["retained_issuer_count"]) < int(row["issuer_count"]):
                    raise ValueError("Unexpected issuer count after exclusion")
                delta = Decimal(revised["recalculated_change_pp"])
                removed += 1
            diffs.append(delta)
        print(f"${size:,} | {removed} groups adjusted | {sum(x > 0 for x in diffs)}"
              f" of {len(diffs)} wider on Sunday | median change {median(diffs):+.6f} pp")
    if changes:
        raise ValueError("Unmatched exclusions")


if __name__ == "__main__":
    main()
