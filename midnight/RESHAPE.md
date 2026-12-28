# Counting missing prices in Polars and DuckDB

Four time columns and 1,260 rows give 5,040 cells. A reshaping step can drop 273 blanks, including all four cells from 26 rows. A zero is an observed minimum. All 840 zeros should stay in the data.

Use the [December CSV](https://feel.cash/research/feel-noon-midnight-stock-quotes-2026-12.csv) in this directory. The [study](https://feel.cash/tokenized-stock-prices/methodology#midnight-study) describes the sampling rules. Each value is the distance from the lowest indicative buy quote, in basis points. The same noon reading can appear on two rows with different start dates. The exercise counts cells in the file, including those repeated observations.

## Run locally

Download this revision or put the three scripts and the unchanged CSV in the same folder. Run these commands there with Python 3.13 in a fresh virtual environment.

```sh
python -m pip install polars==2.2.0 duckdb==2.0.1
python check_reshape.py
```

[The check](check_reshape.py) verifies the file digest, runs [Polars](quotes_polars.py) and [DuckDB](quotes_duckdb.sql), and compares every cell to a separate reading with the Python standard library. It keys the results by start date, stock, order amount, token slot and time column. The comparison rejects duplicate keys. You can run the Polars example by itself. You can also paste the SQL into a fresh DuckDB session started in the same folder.

| Order in USD | Cells | Priced | Missing | At the low |
| ---: | ---: | ---: | ---: | ---: |
| 1,000 | 1,680 | 1,644 | 36 | 280 |
| 10,000 | 1,680 | 1,622 | 58 | 280 |
| 100,000 | 1,680 | 1,501 | 179 | 280 |

The last column counts zeros within the priced cells. DuckDB's simplified `UNPIVOT` returns the 4,767 cells with a value. Its SQL-standard form with `INCLUDE NULLS` keeps the full grid, matching `DataFrame.unpivot` in Polars. The Polars anti join lists the original keys with no prices left if we drop nulls. All 26 are in the largest order size.

The comparison also passed with Polars 1.44.2 and DuckDB 1.5.4. The [SQL exercise](https://docs.feel.cash/developers-and-integrators/missing-stock-quotes-sql) explores a separate issue that arises when you join two snapshots. These are archived indicative prices, before network and Feel fees. A missing reading does not establish whether trading was possible. Feel.cash earns trading fees. AI assisted with the code, tests and text.
