# Quote coverage by issuer

A CSV can contain a price without a timestamp, or a timestamp without a price. Try both cases in Grafana Infinity. The dashboard keeps every row visible and counts the ones that pass three checks.

All 48 rows are fictional. The JSON includes the entire CSV. Opening the dashboard sends no requests to a quote provider. You can inspect the same rows in `synthetic.csv`.

## Load it

1. Use a Grafana instance with the [Infinity plugin](https://grafana.com/grafana/plugins/yesoreyeram-infinity-datasource/) and an Infinity data source. A blank base URL and no authentication work for this exercise.
2. Open **Dashboards → New → Import dashboard**. Upload `quote-coverage.json` or paste its contents and choose **Load**. If the UID `csv-coverage-lab` is already taken, choose a new UID before importing.
3. Choose **Import** and select your Infinity instance in **Data source**. Start with **Buy** and **1k**. The screenshots use Grafana’s light theme.

Tested with Grafana OSS 13.4.1 and Infinity 4.1.9 through file provisioning. The [manual import steps](https://grafana.com/docs/grafana/latest/dashboards/build-dashboards/import-dashboards/) follow Grafana’s documentation.

## Try it

Find `lot-06` on [Buy at 1k](preview.png). Its price is 83.24 USD, but the time is missing. **Usable USD** stays blank. The next row has a time and no price. Both count as **Incomplete**.

Select [Sell at 1k](sell.png). The same contract now has a time and a price of 83.10 USD. The number of quoted rows rises from four to five. Issuer A’s two LAB1 contracts stay separate throughout.

| Side | USD size | Quoted | No liquidity | Not quoted | Incomplete |
|---|---:|---:|---:|---:|---:|
| Buy | 1,000 | 4 | 1 | 1 | 2 |
| Sell | 1,000 | 5 | 1 | 2 | 0 |
| Buy | 10,000 | 3 | 3 | 1 | 1 |
| Sell | 10,000 | 5 | 1 | 2 | 0 |
| Buy | 100,000 | 1 | 4 | 2 | 1 |
| Sell | 100,000 | 2 | 2 | 3 | 1 |

## How it works

The table uses the [CSV backend parser](https://grafana.com/docs/plugins/yesoreyeram-infinity-datasource/latest/data-formats/csv/). It keeps `side` and `size_usd` as strings to match the dropdown values. The [filter](https://grafana.com/docs/plugins/yesoreyeram-infinity-datasource/latest/query/filters/) selects an exact pair.

```text
side == '$side' && size_usd == '$size'
```

- **Quoted** requires `status = ok`, a positive numeric `price_per_share_usd` and a time in UTC format. A null price falls back to zero only inside the comparison. The displayed price stays null.
- **No liquidity** reflects the explicit `no_liquidity` status at this size.
- **Not quoted** reflects `not_quoted`. The source has no answer for that row.
- **Incomplete** catches other cases, including missing fields and unrecognized status values.

A dash represents null. Each row contributes one to exactly one counter. The stat panel [shares the table query](https://grafana.com/docs/grafana/latest/panels-visualizations/query-transform-data/share-query/) before the table hides the counter columns. This keeps both panels on the same response.

## Use another CSV

Edit **Quotes by issuer and network** in a copy of the dashboard. Replace the inline data or change **Source** to **URL** and use a CSV your Grafana server can read. Keep **CSV**, **Backend**, the column mappings, computed columns and filter. To reproduce the URL test, serve `synthetic.csv` from an approved HTTP endpoint and check the same six totals. The query downloads the file before filtering. Keep automatic refresh off while testing.

The nine fields used are `ticker`, `issuer`, `chain`, `address`, `side`, `size_usd`, `status`, `price_per_share_usd` and `quoted_at`. Other columns are ignored. Match the names, units, status meanings and dropdown values to your input. Update the example text and the two-decimal price display if you change the data.

Use one snapshot with one row per ticker, issuer, network, contract, side and size. Duplicate rows count twice. A missing row cannot appear as **Not quoted** unless the source supplies it. The time check accepts a UTC date and time with seconds, optional fractional seconds and a `Z` or `+00:00` suffix. It checks component ranges. Validate calendar dates and freshness at the source.

I work on Feel.cash. Its [CSV endpoint and status definitions](https://docs.feel.cash/developers-and-integrators/tokenized-stocks-api#rest-api) informed the field names. The demo uses invented observations. AI assisted with the example, writing and local tests.
