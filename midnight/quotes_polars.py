import polars as pl

FILE = "feel-noon-midnight-stock-quotes-2026-12.csv"
KEY = ["start_date_ny", "ticker", "order_usd", "contract_slot"]
HOURS = ["noon_bp", "next_hour_bp", "midnight_bp", "next_noon_bp"]

wide = pl.read_csv(
    FILE,
    columns=KEY + HOURS,
    schema_overrides={h: pl.Decimal(precision=22, scale=8) for h in HOURS},
)
long = wide.unpivot(
    on=HOURS, index=KEY, variable_name="hour", value_name="gap_bp"
)
coverage = (
    long.group_by("order_usd")
    .agg(
        pl.len().alias("cells"),
        pl.col("gap_bp").count().alias("priced"),
        pl.col("gap_bp").null_count().alias("missing"),
        (pl.col("gap_bp") == 0).sum().alias("at_low"),
    )
    .sort("order_usd")
)
print(coverage)

priced = long.drop_nulls("gap_bp")
gone = wide.select(KEY).join(priced.select(KEY), on=KEY, how="anti")
print(gone.group_by("order_usd").len().sort("order_usd"))
