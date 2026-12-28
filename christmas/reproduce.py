"""Reproduce the Christmas Day note from the two adjacent CSV files. Python 3.9+."""

import csv
from collections import Counter
from decimal import Decimal
from itertools import product
from pathlib import Path
from statistics import mean, median

FILE = Path(__file__).with_name("feel-christmas-stock-quotes-2026.csv")
DAYS = ("04", "11", "18", "25")
SIZES = (1, 10, 100)
TICKERS = "AAPL AMZN ANT GOOGL INTC META MSFT MSTR NVDA SPCX TSLA".split()
BOTH = ("both", "both_crossed", "both_crossed_over_0.5pct")
STATES = BOTH + ("buy_only", "sell_only", "neither")


def validate(rows):
    expected = set(product(TICKERS, range(10, 16), range(1, 7)))
    keys = {(r["ticker"], int(r["hour_et"]), int(r["slot"])) for r in rows}
    assert keys == expected and len(rows) == len(keys)
    for r, d in product(rows, DAYS):
        for size in SIZES:
            assert r[f"dec{d}_{size}k"] in STATES
        state = r[f"dec{d}_1k"]
        gap = r[f"dec{d}_1k_gap_bp"]
        assert bool(gap) == (state in BOTH)
        if gap:
            value = Decimal(gap)
            assert value.is_finite()
            assert (value < 0) == (state in BOTH[1:])
            assert (value < -Decimal(20000) / 401) == (state == BOTH[2])


def counts(rows, day, size):
    key = f"dec{day}_{size}k"
    freq = Counter(r[key] for r in rows)
    # Every company-hour in this sample contains six different issuers.
    groups = Counter((r["ticker"], r["hour_et"]) for r in rows if r[key] in BOTH)
    return {
        "two_prices": sum(freq[label] for label in BOTH),
        "buy_only": freq["buy_only"],
        "sell_only": freq["sell_only"],
        "neither": freq["neither"],
        "sell_above_buy": freq[BOTH[1]] + freq[BOTH[2]],
        "sell_over_0.5pct_higher": freq[BOTH[2]],
        "at_least_one": len(groups),
        "at_least_three": sum(n >= 3 for n in groups.values()),
    }


def paired(rows, allowed):
    # The same token at the same clock hour on all four dates.
    gaps = [
        [Decimal(row[f"dec{d}_1k_gap_bp"]) for d in DAYS]
        for row in rows
        if all(row[f"dec{d}_1k"] in allowed for d in DAYS)
    ]
    baseline = [median(series[:3]) for series in gaps]
    change = [series[3] - ref for series, ref in zip(gaps, baseline)]
    return {
        "retained": len(gaps),
        "wider": sum(v > 0 for v in change),
        "narrower": sum(v < 0 for v in change),
        "equal": change.count(0),
        "prior_median_bp": median(baseline),
        "dec25_median_bp": median(s[3] for s in gaps),
        "median_change_bp": median(change),
        "mean_change_bp": mean(change),
        "wider_vs_dec04": sum(s[3] > s[0] for s in gaps),
        "narrower_vs_dec04": sum(s[3] < s[0] for s in gaps),
        "median_vs_dec04_bp": median(s[3] - s[0] for s in gaps),
    }


def compare_coverage(rows, first, second):
    pairs = Counter((r[first] in BOTH, r[second] in BOTH) for r in rows)
    return {
        "both": pairs[True, True],
        "first_only": pairs[True, False],
        "second_only": pairs[False, True],
        "neither": pairs[False, False],
    }


def quote_states(rows, start, end):
    """Treat the presence of each quote as distinct from the presence of a pair."""
    def side_state(value):
        return "both" if value in BOTH else value

    return Counter(
        (side_state(row[start]), side_state(row[end]))
        for row in rows
    )


def contract_hours(path, expected):
    with path.open(encoding="ascii", newline="") as f:
        grid = list(csv.DictReader(f))
    assert len(grid) == 7
    total = observed = 0
    for i, row in enumerate(grid):
        assert int(row["dec25_hours_with_both_100k"]) == i
        n = int(row["contracts"])
        prior_zero = int(row["also_zero_across_dec04_11_18"])
        empty = int(row["neither_price_all_six_dec25"])
        assert 0 <= prior_zero <= n and 0 <= empty <= n
        if i:
            assert empty == 0
        total += n
        observed += n * i
    assert total == 66 and observed == expected
    zero = int(grid[0]["contracts"])
    return {
        "contracts": total,
        "both_in_all_six": int(grid[6]["contracts"]),
        "both_in_zero": zero,
        "missing_from_zero_group": zero * 6,
        "missing_in_sample": total * 6 - observed,
        "zero_also_on_three_prior_fridays": int(grid[0]["also_zero_across_dec04_11_18"]),
        "neither_side_in_all_six": int(grid[0]["neither_price_all_six_dec25"]),
    }


def main():
    with FILE.open(encoding="ascii", newline="") as f:
        rows = list(csv.DictReader(f))
    validate(rows)
    print("December 2026 | New York hours starting at 10 through 15")
    for size, day in product(SIZES, DAYS):
        stats = counts(rows, day, size)
        categories = ("two_prices", "buy_only", "sell_only", "neither")
        assert sum(stats[key] for key in categories) == len(rows)
        print(f"Dec {day} at ${1000 * size:,}", stats)

    print("\nTwo prices present on both, the first, the second or neither")
    for first in ("dec18_100k", "dec25_1k"):
        second = "dec25_100k"
        print(first, "vs", second, compare_coverage(rows, first, second))

    states = quote_states(rows, "dec18_100k", "dec25_100k")
    print("\n$100,000 from December 18 to 25, by price availability")
    options = ("both", "buy_only", "sell_only", "neither")
    print("Dec 18 / Dec 25", *options)
    for start in options:
        print(start, *(states[start, end] for end in options))
    print("Gained a pair", sum(n for (a, b), n in states.items() if a != "both" and b == "both"))
    print("Lost a pair", sum(n for (a, b), n in states.items() if a == "both" and b != "both"))
    print("Any change across the four states", sum(n for (a, b), n in states.items() if a != b))

    path = FILE.with_name("feel-christmas-contract-hours-2026.csv")
    expected = counts(rows, "25", 100)["two_prices"]
    print("\nDecember 25 at $100,000 by contract", contract_hours(path, expected))

    print("\nExploratory comparison in basis points for the $1,000 quotes")
    for i, label in enumerate(("no crossed pairs", "allow up to 0.5%", "all pairs"), 1):
        stats = paired(rows, BOTH[:i])
        print(label)
        for key, value in stats.items():
            text = f"{value:.2f}" if isinstance(value, Decimal) else str(value)
            print(f"  {key:<20} {text}")


if __name__ == "__main__":
    main()
