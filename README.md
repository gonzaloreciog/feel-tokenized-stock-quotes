# Tokenized stock quotes across issuers

**Feel.cash · Four studies · November 30 to December 25, 2026**

Does the same token offer the lowest buy price at different order sizes and times of day? When the US stock market closes, do the same tokens still have both a buy and a sell quote?

| Question | Report | Data and calculations |
| --- | --- | --- |
| Does the lowest-priced token change with order size? | [Three order sizes](https://feel.cash/tokenized-stock-prices/methodology#order-size-study) | [1,184 comparisons](#tokenized-stock-quotes-at-three-order-sizes) |
| Is the price range wider on Sundays? | [Three weekends](https://feel.cash/tokenized-stock-prices/methodology#weekend-study) | [Friday to Sunday](weekends/) |
| Did the same tokens have buy and sell prices on Christmas Day? | [Four Fridays](https://feel.cash/tokenized-stock-prices/methodology#christmas-study) | [396 observations per Friday](christmas/) |
| Does the token with the lowest quote at noon still rank first at midnight? | [Noon and midnight](https://feel.cash/tokenized-stock-prices/methodology#midnight-study) | [Ten pairs of trading days](midnight/) |

The studies use indicative onchain quotes before network costs and app fees. Some observations appear in more than one study. **Adding the samples would count some quotes twice.** Feel.cash offers some of these tokens and earns trading fees. We used AI to help prepare the analysis, code and text.

[Use the CSVs in Python](#use-the-csvs-in-python) · [Cite a study](#cite-a-study) · [Check the price methodology](https://feel.cash/tokenized-stock-prices/methodology)

## Tokenized stock quotes at three order sizes


**Feel.cash · November 30 to December 24, 2026 · Analysis dated December 27, 2026**

[Study on Feel.cash](https://feel.cash/tokenized-stock-prices/methodology#order-size-study) · [Two-page report (PDF)](https://feel.cash/research/feel-tokenized-stock-gaps-2026-12.pdf) · [Hourly dataset (CSV)](feel-tokenized-stock-gaps-2026-12.csv)

How often does the lowest quoted price for a tokenized stock come from a different issuer when the order grows from $1,000 to $100,000? In this sample it happened in **896 of 1,184 comparisons (75.68%)**. Keeping the issuer with the lowest $1,000 quote would have raised the $100,000 price per share by a median **0.14%** across all 1,184 comparisons, including those where the issuer stayed the same.

The range across all issuers was wider. The median difference between the highest and lowest quotes rose from **0.20%** at $1,000 to **0.34%** at $10,000 and **3.43%** at $100,000. The range was larger at $100,000 than at $1,000 in 1,149 of 1,184 comparisons (97.04%). These figures describe indicative quotes. No trades were executed for this study.

## Results by ticker

The gaps compare the highest and lowest prices per share within an hour. The last column shows how often the lowest-priced issuer differed between the smallest and largest order.

| Ticker | Hours | Gap at $1K | Gap at $10K | Gap at $100K | Issuer changed |
| --- | ---: | ---: | ---: | ---: | ---: |
| MSFT | 108 | 0.37% | 0.83% | 8.14% | 85.19% |
| AMZN | 109 | 0.16% | 0.33% | 5.76% | 57.80% |
| GOOGL | 109 | 0.17% | 0.34% | 5.57% | 58.72% |
| META | 109 | 0.19% | 0.31% | 5.50% | 76.15% |
| AAPL | 109 | 0.19% | 0.55% | 5.30% | 74.31% |
| INTC | 98 | 0.44% | 1.86% | 4.04% | 92.86% |
| MSTR | 106 | 0.32% | 0.73% | 3.27% | 86.79% |
| NVDA | 109 | 0.17% | 0.17% | 1.94% | 64.22% |
| TSLA | 109 | 0.13% | 0.18% | 1.43% | 68.81% |
| ANT | 109 | 0.24% | 0.25% | 0.43% | 80.73% |
| SPCX | 109 | 0.13% | 0.14% | 0.39% | 88.99% |
| ALL | 1184 | 0.20% | 0.34% | 3.43% | 75.68% |

[Hourly comparisons](feel-tokenized-stock-gaps-2026-12.csv) · [Summary](feel-tokenized-stock-summary-2026-12.csv) · [Live quotes by issuer](https://feel.cash/tokenized-stock-prices) · [Issuer documents](https://feel.cash/tokenized-stock-issuers)

## Sample

We selected 11 companies for which several issuers offered tokenized versions. The tickers are AAPL, AMZN, ANT, GOOGL, INTC, META, MSFT, MSTR, NVDA, SPCX and TSLA. The issuer labels were Backpack, bStocks, Coinbase, Ondo, Robinhood and xStocks. The sample was selected for coverage. It does not represent every company or every way to trade a tokenized stock.

For each company and UTC hour, we compared the same issuers at all three purchase amounts. An issuer needed a valid buy quote for every amount. At least three issuers had to qualify. The set could vary across companies and hours. Of the 1,184 comparisons, 80 included three issuers, 305 included four, 283 included five and 516 included all six. This gives 5,971 issuer observations and 17,913 quotes, three for each issuer observation.

We used the first available hourly record for each token from the [Feel.cash quote board](https://feel.cash/tokenized-stock-prices). Quotes can be taken at slightly different times within an hour. Each quote reflects an onchain route, adjusted for how many shares a token represents. The board omits unusually distant quotes. Network costs and app trading fees are excluded. [How Feel.cash compares prices](https://feel.cash/tokenized-stock-prices/methodology).

Only full UTC hours inside the regular US equity session were eligible. We used weekday intervals starting at 15:00 through 20:00 UTC, corresponding to 10 a.m. through 3 p.m. in New York. The final hour ends at 4 p.m. New York time. On December 24 we used only hours starting at 15:00, 16:00 and 17:00 UTC because the market closed at 1 p.m. New York time. The opening half-hour was excluded. See the [NYSE trading schedule](https://www.nyse.com/trade/hours-calendars) and [Nasdaq's December 2026 early-close notice](https://www.nasdaqtrader.com/TraderNews.aspx?id=UTP2026-37).

The earliest included hour started on November 30 at 17:00 UTC. The latest started on December 24 at 17:00 UTC. The file covers 109 distinct hourly intervals across 19 trading days. Each company contributed 98 to 109 observations.

## Calculations

The main file, `feel-tokenized-stock-gaps-2026-12.csv`, has one row per company and hour. All percentage columns use percentage units. A value of 0.50 means 0.50%. Each row receives equal weight.

| Column | Meaning |
| --- | --- |
| `hour_utc` | Start of the one-hour interval, in UTC |
| `ticker` | Company ticker |
| `issuer_count` | Number of issuers with quotes at all three amounts |
| `gap_1k_pct`, `gap_10k_pct`, `gap_100k_pct` | At each purchase amount, 100 × (highest quoted price per share ÷ lowest quoted price per share − 1) |
| `cheapest_changed` | 1 if the issuer with the lowest buy quote differed between $1,000 and $100,000, otherwise 0. There were no ties for the lowest quote at either amount |
| `extra_100k_pct` | 100 × (the $100,000 price per share from the issuer with the lowest $1,000 quote ÷ the lowest $100,000 price per share − 1) |
| `gap_100k_without_highest_pct` | The $100,000 range recalculated after removing just the highest quote, using the same denominator |

The last column checks how much one unusually expensive quote can affect the range. Removing it in each comparison brought the median $100,000 range down to 0.64%. This calculation leaves at least two issuers per comparison.

## Reproduce the summary

Keep `reproduce.py` and the main CSV in the same folder. Run the following with Python 3.9 or later.

```sh
python3 reproduce.py > reproduced.csv
```

Compare the result with `feel-tokenized-stock-summary-2026-12.csv`. The script calculates medians separately for each company and for all observations pooled together. The ALL row uses each company and hour once. The hourly CSV stores percentages to eight decimal places. The summary shows median percentages to four places and frequencies to two.

To reproduce the 97.04% figure, count the rows where `gap_100k_pct` is greater than `gap_1k_pct` and divide by 1,184. The CSV contains derived comparisons. It lets readers check the summary without access to individual quotes. It does not contain the underlying token prices or identify the issuer with the lowest quote in each hour.

## Does the result hold with all six issuers?

In 516 comparisons covering eight companies, all six issuers quoted every amount. The lowest-priced issuer changed in 383 of them (74.22%). Keeping the issuer with the lowest $1,000 quote at $100,000 added a median 0.0965% across these 516 observations. Companies and hours differ across groups, so this check cannot establish what adding an issuer does to prices.

The full range and the cost of sticking with one issuer answer different questions. Of the 1,184 comparisons, 458 had a gap of at least 5% between the highest and lowest $100,000 quotes. Only 20 showed a difference that large between the $100,000 quote from the lowest-priced $1,000 issuer and the lowest available $100,000 quote.

Run `python3 sensitivity.py` to recreate the [breakdown by number of issuers](feel-quote-sensitivity-2026-12.csv). The three final columns are counts of company hours. They measure whether the range widened with size and whether either of the two differences at $100,000 reached 5%.

## Explore the data visually

The optional [Panel and HoloViews notebook](examples/) lets you filter the sample by issuer coverage and company. It starts with synthetic prices. A separate exercise loads this study’s CSV. [View the historical chart](examples/study.png).

To inspect missing observations before comparing prices, try the [Grafana Infinity dashboard](examples/grafana/). It keeps a missing timestamp separate from a missing price and counts each row once. All 48 example rows are fictional.

## Interpretation and limits

Issuer terms, backing and holder rights can differ. These comparisons describe quoted prices alone. They cannot establish realized savings, returns, execution quality or which issuer is preferable. Missing quotes can reflect unavailable routes, liquidity limits or incomplete data. Requiring all three amounts favors issuers able to quote larger orders. The sample excludes direct institutional issuance, redemptions and centralized order books. Repeated observations of the same company can be correlated.

**Disclosure.** Feel.cash produced this study. Feel offers some of the tokenized stocks covered here and earns trading fees. The analysis and replication materials were prepared with AI assistance.

## Use the CSVs in Python

Each study includes data and a Python script that runs locally. This example reads two versioned files from the public releases. It compares order sizes in one study and days of the week in the other.

```python
import csv
from io import StringIO
from urllib.request import urlopen

base = "https://github.com/gonzaloreciog/feel-tokenized-stock-quotes/releases/download"

def comparisons(release, filename):
    with urlopen(f"{base}/{release}/{filename}", timeout=30) as response:
        return list(csv.DictReader(StringIO(response.read().decode("utf-8"))))

orders = comparisons("v2026.12", "feel-tokenized-stock-gaps-2026-12.csv")
weekends = comparisons("v2026.12-weekends", "feel-weekend-stock-quotes-2026-12.csv")

changes = sum(int(row["cheapest_changed"]) for row in orders)
pairs = [row for row in weekends if row["order_usd"] == "1000"]
wider = sum(float(row["sunday_gap_pct"]) > float(row["friday_gap_pct"]) for row in pairs)

print(f"Lowest-priced issuer changed with order size in {changes} of {len(orders)} comparisons.")
print(f"The quote gap widened on Sunday in {wider} of {len(pairs)} comparisons at $1,000.")
```

The two lines should report **896 of 1,184** and **96 of 198**. At the larger $100,000 size, nine weekend rows lack enough issuers for a comparison. Leave those cells empty when importing the data.

## Two ways to check for missing quotes

For Christmas, first compare the totals for December 18 and 25 on the [one-page chart](https://feel.cash/research/feel-christmas-quote-map-2026.pdf). At $100,000, each Friday had 335 observations with both a buy and a sell price. Now match the same token and hour in the [data](christmas/). Only 315 had both prices on both dates. In 20 cases the pair appeared and in 20 it disappeared. Match slots within each company and hour only.

For the overnight study, a blank means the buy quote is missing. Zero marks the lowest available buy quote. It can occur more than once if prices tie. [Joining the two hours in SQL](https://docs.feel.cash/developers-and-integrators/missing-stock-quotes-sql) shows why an inner join hides five missing midnight quotes even though it preserves all 210 groups. [Reshaping the same data in Polars and DuckDB](midnight/RESHAPE.md) shows how to keep empty cells. The [worked example](https://docs.feel.cash/developers-and-integrators/unpivot-missing-quotes) explains why that changes the denominator.

<a name="cite-either-study"></a>

## Cite a study

Use the report title, date and link below. Include the data version if you used the CSV. These links open the relevant section of the study page.

- Feel.cash (December 27, 2026). [How order size changes tokenized stock quotes](https://feel.cash/tokenized-stock-prices/methodology#order-size-study). [Data v2026.12](https://github.com/gonzaloreciog/feel-tokenized-stock-quotes/releases/tag/v2026.12).
- Feel.cash (December 27, 2026). [Do tokenized stock quotes differ more on Sundays?](https://feel.cash/tokenized-stock-prices/methodology#weekend-study) [Data v2026.12-weekends](https://github.com/gonzaloreciog/feel-tokenized-stock-quotes/releases/tag/v2026.12-weekends).
- Feel.cash (December 27, 2026). [Did tokenized stocks still show buy and sell prices on Christmas Day?](https://feel.cash/tokenized-stock-prices/methodology#christmas-study) [Data v2026.12-christmas.1](https://github.com/gonzaloreciog/feel-tokenized-stock-quotes/releases/tag/v2026.12-christmas.1).
- Feel.cash (December 28, 2026). [Did the same token have the lowest buy quote at noon and midnight?](https://feel.cash/tokenized-stock-prices/methodology#midnight-study) [Data v2026.12-midnight](https://github.com/gonzaloreciog/feel-tokenized-stock-quotes/releases/tag/v2026.12-midnight).

The [correction to the Christmas report](https://github.com/gonzaloreciog/feel-tokenized-stock-quotes/releases/tag/v2026.12-christmas.1) distinguishes the 40 observations that gained or lost a complete pair from all 52 that changed price availability. The CSV files are unchanged.

Import the four entries as [BibTeX](references.bib), [RIS](references.ris) or [CSL JSON](references.json). [CITATION.cff](CITATION.cff) describes the whole collection.

[Report a data issue](https://docs.feel.cash/more/status-and-support#report-a-data-error) · [Terms for live quotes](https://feel.cash/agents#terms)
