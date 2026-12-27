"""Recompute checks for quote coverage and order size with Python 3.9+."""
import csv
import sys
from pathlib import Path
from reproduce import DATA, load, summary


def sensitivity(rows):
    for count in ("3", "4", "5", "6", "all"):
        group = [r for r in rows if count == "all" or r["issuer_count"] == count]
        stats = summary(count, group)
        del stats["ticker"]
        yield {
            "issuers_in_comparison": count,
            "unique_companies": len({r["ticker"] for r in group}),
            **stats,
            "gap_wider_at_100k_count": sum(r["gap_100k_pct"] > r["gap_1k_pct"] for r in group),
            "gap_100k_at_least_5pct_count": sum(r["gap_100k_pct"] >= 5 for r in group),
            "extra_100k_at_least_5pct_count": sum(r["extra_100k_pct"] >= 5 for r in group),
        }


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name(DATA)
    table = list(sensitivity(load(path)))
    writer = csv.DictWriter(sys.stdout, fieldnames=table[0].keys(), lineterminator="\n")
    writer.writeheader()
    writer.writerows(table)
