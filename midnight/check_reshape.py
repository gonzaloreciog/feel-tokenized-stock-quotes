"""Cross-check every cell in the published comparison. Run from this directory."""

import csv
import hashlib
from decimal import Decimal
from pathlib import Path

import duckdb

CSV = Path("feel-noon-midnight-stock-quotes-2026-12.csv")
SHA256 = "a0d497191875507727641097c1194989e0a55fb63f8b4cf08fd629876956953a"
HOURS = ("noon_bp", "next_hour_bp", "midnight_bp", "next_noon_bp")
SELECT = "SELECT start_date_ny, ticker, order_usd, contract_slot, hour, gap_bp FROM "
COUNTS = [
    (1000, 1680, 1644, 36, 280),
    (10000, 1680, 1622, 58, 280),
    (100000, 1680, 1501, 179, 280),
]


def check(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label} differs from the reference")


def keyed(rows):
    cells = {}
    for *fields, value in rows:
        key = tuple(fields)
        if key in cells:
            raise ValueError(f"Duplicate key {key!r}")
        cells[key] = value
    return cells


def csv_rows():
    with CSV.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            for hour in HOURS:
                yield (
                    row["start_date_ny"],
                    row["ticker"],
                    int(row["order_usd"]),
                    int(row["contract_slot"]),
                    hour,
                    Decimal(row[hour]) if row[hour] else None,
                )


def main():
    check("CSV checksum", hashlib.sha256(CSV.read_bytes()).hexdigest(), SHA256)
    grid = keyed(csv_rows())
    priced = {k: v for k, v in grid.items() if v is not None}
    lost = {k[:-1] for k in grid} - {k[:-1] for k in priced}
    check("All cells", len(grid), 5040)
    check("Observed cells", len(priced), 4767)
    check("Zeros", sum(x == 0 for x in priced.values()), 840)
    check("Keys without any price", (len(lost), {k[2] for k in lost}), (26, {100000}))

    import quotes_polars as pl_example

    check("Polars coverage", pl_example.coverage.rows(), COUNTS)
    check("Polars unpivot", keyed(pl_example.long.iter_rows()), grid)
    check("Polars observed cells", keyed(pl_example.priced.iter_rows()), priced)
    check("Polars anti join", set(pl_example.gone.iter_rows()), lost)

    sql = Path("quotes_duckdb.sql").read_text(encoding="utf-8")
    with duckdb.connect(":memory:") as db:
        check("DuckDB coverage", db.execute(sql).fetchall(), COUNTS)
        check("DuckDB UNPIVOT", keyed(db.execute(SELECT + "priced").fetchall()), priced)
        full = keyed(db.execute(SELECT + "grid").fetchall())
        check("DuckDB INCLUDE NULLS", full, grid)
    print("Both complete grids match the CSV, including 273 blanks and 840 zeros.")


if __name__ == "__main__":
    main()
