"""Reproduce the noon and midnight study. Python 3.9+, standard library only."""
import csv
import hashlib
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
from statistics import mean, median

FILE = Path(__file__).with_name("feel-noon-midnight-stock-quotes-2026-12.csv")
SHA256 = "a0d497191875507727641097c1194989e0a55fb63f8b4cf08fd629876956953a"
DATES = tuple(date(2026, 12, d) for d in (7, 8, 9, 10, 14, 15, 16, 17, 21, 22))
STOCKS = ("AAPL", "AMZN", "GOOGL", "META", "MSFT", "NVDA", "TSLA")
SIZES = (1000, 10000, 100000)
TIMES = ("noon", "next_hour", "midnight", "next_noon")
PANELS = ("observed", "both", "four", "six", "all_sizes", "large_cross", "any_cross")


def load(path=FILE):
    """Read the fixed panel and check repeated noon snapshots across adjacent days."""
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        raise ValueError("This file differs from the published CSV. Check the release.")
    groups = defaultdict(dict)
    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            key = (date.fromisoformat(row["start_date_ny"]), row["ticker"], int(row["order_usd"]))
            slot = int(row["contract_slot"])
            if slot in groups[key]:
                raise ValueError("Duplicate contract in a group")
            points = []
            for h in TIMES:
                bp, flag = row[h + "_bp"], row[h + "_sell_flag"]
                if bool(bp) != bool(flag):
                    raise ValueError("The quote and flag must be present together")
                if bp and (not Decimal(bp).is_finite() or Decimal(bp) < 0 or flag not in ("0", "1", "2")):
                    raise ValueError("Unexpected value or flag")
                points.append((Decimal(bp), int(flag)) if bp else (None, None))
            groups[key][slot] = points
    if set(groups) != set(product(DATES, STOCKS, SIZES)):
        raise ValueError("Unexpected company, date or amount")
    for group in groups.values():
        if set(group) != set(range(1, 7)):
            raise ValueError("Expected six contract slots")
        for h in range(4):
            observed = [v[h][0] for v in group.values() if v[h][0] is not None]
            if observed and min(observed) != 0:
                raise ValueError("An observed minimum must have zero excess")

    def snapshot(day, ticker, hour):
        return Counter(
            tuple(groups[day, ticker, size][i][hour] for size in SIZES)
            for i in range(1, 7)
        )

    for day, ticker in product(DATES, STOCKS):
        following = day + timedelta(days=1)
        if following in DATES and snapshot(day, ticker, 3) != snapshot(following, ticker, 0):
            raise ValueError("Repeated noon readings do not agree")
    return dict(groups)


def compare(first, later, required=3):
    """Values are excesses in bp, keyed by slot. Handle ties at either end."""
    if min(len(first), len(later)) < required:
        return ("excluded", None, None, False)
    start = {i for i in first if first[i] == min(first.values())}
    end = {i for i in later if later[i] == min(later.values())}
    remaining = start.intersection(later)
    n, k, hits = len(first), len(start), len(end.intersection(first))
    benchmark = 1 - Fraction(comb(n - hits, k), comb(n, k))
    tied = max(len(start), len(end)) > 1
    if not remaining:
        return ("missing", None, benchmark, tied)
    kept = min(later[i] for i in remaining)
    low = min(later.values())
    # The best offer in a restricted panel can be above the full panel's minimum.
    excess = 10000 * (kept - low) / (10000 + low)
    status = "same" if start.intersection(end) else "changed"
    return (status, excess, benchmark, tied)


def results(groups, size=1000, hour=2, panel="observed"):
    """Return one comparison per starting day and stock. Hour 2 is midnight."""
    if size not in SIZES or panel not in PANELS or hour not in (1, 2, 3):
        raise ValueError("Invalid size, panel or hour")
    rows = {}
    for d, ticker in product(DATES, STOCKS):
        group = groups[d, ticker, size]
        slots = set(group)
        if panel in ("both", "four", "six", "all_sizes"):
            hours = (0, hour) if panel == "both" else range(4)
            sizes = SIZES if panel == "all_sizes" else (size,)
            slots = {
                i for i in slots
                if all(groups[d, ticker, s][i][h][0] is not None for s, h in product(sizes, hours))
            }
        if panel in ("large_cross", "any_cross"):
            max_flag = 1 if panel == "large_cross" else 0
            slots = {
                i for i in slots
                if all((group[i][h][1] or 0) <= max_flag for h in (0, hour))
            }
        first, later = [
            {i: group[i][h][0] for i in slots if group[i][h][0] is not None}
            for h in (0, hour)
        ]
        rows[d, ticker] = compare(first, later, 6 if panel == "six" else 3)
    return rows


def summary(rows):
    counts = Counter(r[0] for r in rows.values())
    usable = [r for r in rows.values() if r[0] != "excluded"]
    excess = [r[1] for r in usable if r[1] is not None]
    changes = [r[1] for r in usable if r[0] == "changed"]
    return {
        "assessed": len(usable),
        "excluded": counts["excluded"],
        "same": counts["same"],
        "changed": counts["changed"],
        "missing": counts["missing"],
        "ties": sum(r[3] for r in usable),
        "same_pct": 100 * counts["same"] / len(usable) if usable else None,
        "random_pct": float(100 * mean(r[2] for r in usable)) if usable else None,
        "priced": len(excess),
        "median_bp": median(excess) if excess else None,
        "changed_median_bp": median(changes) if changes else None,
        "over_1": sum(v > 1 for v in excess),
        "over_10": sum(v > 10 for v in excess),
        "over_50": sum(v > 50 for v in excess),
    }


def coverage(groups):
    """Count observed buys once, even when next noon is also another baseline."""
    counts = Counter()
    for (d, ticker, size), group in groups.items():
        for h in range(4):
            if h == 3 and d + timedelta(days=1) in DATES:
                continue
            counts[size, "possible"] += len(group)
            counts[size, "observed"] += sum(row[h][0] is not None for row in group.values())
    return counts


def show(label, rows):
    def fmt(x):
        if x is None:
            return ""
        return f"{x:.4f}" if isinstance(x, (float, Decimal)) else str(x)
    print(",".join([label] + [fmt(n) for n in summary(rows).values()]))


def report():
    groups = load()
    main = results(groups)
    counts = coverage(groups)
    print("order_usd,distinct_buy_slots,observed_buys")
    for s in SIZES:
        print(s, counts[s, "possible"], counts[s, "observed"], sep=",")
    print("\norder_usd,later_hour,panel," + ",".join(summary(main)))
    for size, h, panel in product(SIZES, (1, 2, 3), PANELS):
        show(f"{size},{TIMES[h]},{panel}", results(groups, size, h, panel))
    print("\nnext_hour_status,midnight_status,comparisons_at_1000")
    first = results(groups, hour=1)
    cross = Counter((first[k][0], main[k][0]) for k in main)
    for (a, b), n in sorted(cross.items()):
        print(a, b, n, sep=",")

    print("\nsubset," + ",".join(summary(main)))
    for col, levels in enumerate((DATES, STOCKS)):
        for v in levels:
            show(str(v), {k: z for k, z in main.items() if k[col] == v})
            show("without_" + str(v), {k: z for k, z in main.items() if k[col] != v})
    print("\nstart_date_ny,ticker,midnight_status,excess_bp,strict_cross_check")
    strict = results(groups, panel="any_cross")
    for (day, ticker), (result, excess, _, _) in main.items():
        print(day, ticker, result, "" if excess is None else f"{excess:.8f}",
              strict[day, ticker][0], sep=",")


if __name__ == "__main__":
    report()
