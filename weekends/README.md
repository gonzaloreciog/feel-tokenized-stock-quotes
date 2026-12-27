# Do tokenized stock quotes differ more on Sundays?

**Feel.cash · Three December weekends · Published December 27, 2026**

At $1,000, the gap between issuers was wider on Sunday than on Friday in **96 of 198 comparisons** and narrower in 102. For Nvidia the split was nine and nine. For Apple it was 14 and four. Each comparison holds the company, clock hour, order size and set of tokens fixed across Friday, Saturday and Sunday.

A gap here measures how much the highest indicative buy price per share exceeds the lowest. It says nothing about the difference between the bid and the ask on a single venue.

[Download the comparison grid](feel-weekend-stock-quotes-2026-12.csv) · [Results by company and weekend](feel-weekend-summary-2026-12.csv) · [Results by issuer coverage](feel-weekend-coverage-2026-12.csv) · [How the quote board works](https://feel.cash/tokenized-stock-prices/methodology)

## What changes with the order?

| Buy amount | Groups | Friday | Saturday | Sunday | Wider on Sunday | Median paired change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1,000 | 198 | 0.246% | 0.266% | 0.254% | 96 of 198 | −0.009 pp |
| $10,000 | 198 | 0.442% | 0.455% | 0.439% | 85 of 198 | −0.023 pp |
| $100,000 | 189 | 3.300% | 4.115% | 4.170% | 109 of 189 | +0.090 pp |

The middle three columns are the median gaps on each day. The last column subtracts Friday from Sunday **within each group first**, then takes the median of those changes. The unit is percentage points (pp).

This distinction matters even at $1,000. Sunday's median gap was slightly higher, yet 102 groups narrowed. The middle observation in the Sunday ranking can be a different company or hour from the middle observation on Friday. At $100,000, subtracting the two daily medians gives +0.870 pp. The typical paired change was +0.090 pp.

### The same calculation, three weekends

| Friday through Sunday | Wider at $1,000 | Wider at $10,000 | Wider at $100,000 |
| --- | ---: | ---: | ---: |
| December 4–6 | 35 of 66 | 30 of 66 | 32 of 63 |
| December 11–13 | 33 of 66 | 29 of 66 | 41 of 62 |
| December 18–20 | 28 of 66 | 26 of 66 | 36 of 64 |

These observations come from three weekends. Repeated hours for a company and companies exposed to the same market conditions are related. The counts describe this sample. They cannot establish a typical Sunday effect, a cause or an investment strategy.

## How much does coverage matter?

The primary comparison uses the $1,000 quote, the smallest available on the public board. The other sizes are secondary. We also explored issuer counts and contrasts between sizes after the main calculation.

* **Hold all three amounts fixed as well.** Require the same tokens to quote all nine day and size combinations. That leaves 186 groups, including only seven of the 18 Intel groups. Sunday's gap at $1,000 was wider in 94, with a median change of +0.003 pp. At $100,000 it was wider in 109, with a median change of +0.098 pp.
* **Require all six issuers.** Only 58 of those 186 groups remain. At $100,000 the gap widened in 29 and narrowed in 29. The median change was −0.004 pp. The mix of companies and hours changes when we require more issuers.
* **Drop the highest quote each day.** At $1,000 the median change becomes +0.001 pp across 198 groups. At $100,000 it becomes +0.180 pp across 189. The excluded issuer can differ by day. Expensive and unusually low quotes can both affect a range.
* **Compare order sizes within the same group.** In the 186 groups with common coverage, subtract the $1,000 paired change from the $100,000 paired change. The difference is positive in 107 groups. Its median is +0.073 pp across the sample and −0.033, +0.160 and +0.043 pp across the individual weekends. The first weekend points in the other direction.

### One outlier worth checking

On December 11 at 1 p.m. New York time, Strategy (MSTR) had a 10.72% gap at $1,000. Dropping the highest quote still left 10.66%. The unusually low buy quote also had a sell quote more than 0.5% above it. The two sides can refer to different moments.

We ran an extra check after seeing that observation. Whenever a sell quote exceeded the buy quote for the same token and amount by more than 0.5%, we dropped that token for all three days of that comparison. Five of 9,477 matched buy quotes triggered the check. Another 154 had no sell quote to check and were retained.

At $1,000, Sunday's gap was wider in 98 of 198 groups after the adjustment, with a median change of −0.005 pp. The $10,000 and $100,000 counts remained 85 of 198 and 109 of 189. The supplemental CSV records the initial and revised changes for the five affected groups. Readers can recompute these totals, though the original quote histories needed to identify the flags are outside the file.

## Data and method

We used [Feel's indicative onchain buy quotes](https://feel.cash/tokenized-stock-prices) for AAPL, AMZN, ANT, GOOGL, INTC, META, MSFT, MSTR, NVDA, SPCX and TSLA. We kept the companies from our [order size study](https://feel.cash/tokenized-stock-prices/methodology#order-size-study), chosen for coverage. All 198 Friday company-hours also appear in that study, though the matched tokens can differ. This is an extension of that work. Adding the two samples would double-count some Friday quotes.

The sample contains the three complete Friday-to-Sunday periods within the original window of November 30 through December 24. [December 25 was a US equity market holiday](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-79). For each day we took the six hours starting at 10 a.m. through 3 p.m. in New York (15:00 to 20:00 UTC). They fall entirely within Friday's [regular US session](https://www.nyse.com/trade/hours-calendars). The board marked those Fridays as regular hours and the Saturday and Sunday observations as closed for the underlying market.

We used the first recorded observation per token in each hour. For each of the 198 possible groups at each size, a token must have a positive buy quote on all three days. We compare only groups with at least three eligible issuers. The issuer set may change between hours and between sizes. There was one token per issuer per company in each observed hour. The six issuers were Backpack, bStocks, Coinbase, Ondo, Robinhood and xStocks. We matched 66 chain and contract combinations to the [public listings](https://api.feel.cash/v1/stocks/quotes.csv) on December 27. The hourly table held 3,560 of 3,564 possible token records. Twelve recorded observations had no available buy price at any of the three sizes.

Each daily gap is `100 × (highest price per share / lowest price per share − 1)`. The board adjusts for shares per token. We computed the gaps at eight decimal places, used equal weight per eligible group and rounded the displayed summaries. The three amount-specific panels match 1,124, 1,109 and 926 token triplets, or 9,477 indicative buy quotes. The stricter sample reuses a subset.

## Reproduce the tables

Download the comparison grid, the [five adjusted comparisons](crossed-quote-check.csv) and the three Python files into one directory. Python 3.9 or later is sufficient. There are no package installs, API keys or live market requests.

```sh
python3 reproduce.py > summary.csv
python3 -B sensitivity.py > coverage.csv
python3 -B check_crossed.py
```

Compare those files with the two results tables linked above. The third command prints the adjusted counts and median changes. The scripts validate the complete grid, required dates, positive coverage and ordering of ranges. The CSV contains derived comparisons. It lets readers reproduce the tables without access to individual quote histories.

* Each of the 594 rows represents a Friday hour in UTC, ticker and USD order amount. Saturday and Sunday start 24 and 48 hours after that Friday timestamp.
* `issuer_count` covers the tokens present for all three days at that amount. Columns beginning with `common_` keep only the tokens present on all three days at all three amounts. A blank group of fields means fewer than three issuers qualified. A zero is a measured value.
* `gap_pct` uses the full set of eligible issuers. `gap_ex_high_pct` removes one highest quote per day before measuring the gap. A value of 0.25 means 0.25%.
* In the summary files, `by_size` denotes the amount-specific sample and `common` the stricter sample. The `100000 minus 1000` rows compare the two paired changes in each common group.

## Limits and disclosure

The board skips some sizes when liquidity is low and filters quotes more than 10% from its anchor. Missing prices can reflect those rules, a route that did not quote, or missing observations. Requiring coverage across multiple days can omit the least liquid tokens. Different issuers can be observed minutes apart. These data describe dispersion across onchain buy quotes before network and app fees. They exclude direct issuance, redemption and centralized exchange order books. No orders were placed for this study.

Feel.cash offers trading in some of these tokens and earns fees. The analysis and replication materials were prepared with AI assistance. [Report a data issue](https://docs.feel.cash/more/status-and-support#report-a-data-error).

### Suggested citation

Feel.cash (2026). *Do tokenized stock quotes differ more on Sundays?* December 27, 2026. [Comparison tables and methodology](https://github.com/gonzaloreciog/feel-tokenized-stock-quotes/tree/v2026.12-weekends/weekends).
