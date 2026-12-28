# Did the same token have the lowest buy quote at noon and midnight?

**For a \$1,000 purchase of a tokenized stock, the lowest buy quote switched to a different issuer’s token in 43 of 69 comparisons.** The gap at midnight was often small. In 33 of those 43 cases, the token with the lowest quote at noon was within 0.1% of the midnight low.

A match at the endpoints can hide movement between them. The token with the lowest buy quote at noon also ranked first at midnight in 26 comparisons. In 12 of those 26 it had already lost first place in the 1 p.m. reading.

[Comparison data](feel-noon-midnight-stock-quotes-2026-12.csv) · [Python code](reproduce.py) · [Tests](test_reproduce.py) · [Live price board](https://feel.cash/tokenized-stock-prices) · [How Feel.cash measures prices](https://feel.cash/tokenized-stock-prices/methodology)

## What we compared

We took ten pairs of consecutive full US trading days from December 7 through 23, 2026. Each pair starts on December 7, 8, 9, 10, 14, 15, 16, 17, 21 or 22. We compared the noon hour on the starting day with the midnight hour at the start of the next day. No pair crossed a weekend. We also checked 1 p.m. on the starting day and noon on the following day.

All hours use New York time. Noon covers 12:00 through 12:59 and midnight covers 00:00 through 00:59. Feel.cash keeps the first reading saved for a token in each hourly interval. We cannot align the quotes within a minute or determine the exact time between two readings. The comparisons use indicative onchain buy prices per share, before Feel and network fees. We placed no orders. The gap says nothing about whether an order would have filled at either price.

We chose Apple (AAPL), Amazon (AMZN), Alphabet Class A (GOOGL), Meta (META), Microsoft (MSFT), Nvidia (NVDA) and Tesla (TSLA) for their broad coverage. For each we tracked one contract per issuer from Backpack on Solana, bStocks on BNB Chain, Coinbase on Base, Ondo on Ethereum, Robinhood on Robinhood Chain and xStocks on Solana. We checked the 42 contracts by company, issuer, chain and address. The tokens can differ in rights, liquidity and eligibility. We compare quotes for the tokens. Trading venues or routing services can supply those quotes independently of the issuer. Coverage on the board includes tokens shown for comparison only.

The calendar reflects the [start of longer trading hours at Nasdaq](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-77), [NYSE Arca hours](https://www.nyse.com/trade/equities/extended-hours-trading) and the [December holiday schedule](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-79). No exchange quotes enter the calculation. These data cannot tell us whether the new hours caused any price changes.

## How to read one comparison

The unit is one stock on one starting day at a fixed amount. At each end, require positive buy quotes from at least three of the six issuers. Count the lowest quoted price at each end independently. If too few prices are present, exclude the comparison. At \$1,000 that excluded Microsoft on December 9, with two noon quotes and six at midnight. The remaining 69 comparisons used 816 prices across the two hours.

* **Same** means at least one token with the lowest quote at noon also had the lowest quote in the later hour.
* **Changed** means a noon leader still had a quote, but a different issuer’s token had a lower price.
* **Missing** means none of the noon leaders had a quote in the later hour. This says only what the archive captured. We give these cases no gap value.
* **Gap** is the percentage by which the lowest later quote for the noon leaders exceeded the lowest quote then available. Both prices in this calculation come from the **later** hour. In basis points, compute `10,000 × (later quote for noon leader / later minimum − 1)`. One basis point (bp) is 0.01%. The gap measures neither the stock's return nor trading savings.

We found no ties at the minimum in the primary comparison. The script handles ties at either end.

| Purchase size | Assessed | Same | Changed | Missing | Gap above 0.1% | Median gap, priced | Median gap, changes only |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| \$1,000 | 69 | 26 | 43 | 0 | 10 of 69 | 2.39 bp | 4.57 bp |
| \$10,000 | 70 | 31 | 36 | 3 | 13 of 67 | 0.77 bp | 7.33 bp |
| \$100,000 | 70 | 39 | 29 | 2 | 20 of 68 | 0.00 bp | 14.78 bp |

The first median includes matches at zero. Each size can have a different set of quotes. At \$1,000 the gap exceeded 1 bp in 41 cases, 10 bp in 10 and 50 bp in three. We observed prices for all six tokens at both ends in 61 comparisons. Five were present at both ends in four comparisons and four in another four. In one comparison the midnight minimum came from a contract that had no noon quote.

## How much did timing and coverage matter?

| Later hour at \$1,000 | Same | Changed | Missing | Assessed | Same with at least three contracts quoted in all four hours | Same with all six in all four hours |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 p.m. | 33 | 36 | 0 | 69 | 33 of 68 | 29 of 52 |
| Midnight | 26 | 43 | 0 | 69 | 26 of 68 | 21 of 52 |
| Next noon | 33 | 32 | 3 | 68 | 36 of 68 | 26 of 52 |

The last two columns recompute each minimum using the same contracts across all four hours. The file also lets you hold contracts fixed across **all hours and amounts**. In that case the same token had the lowest price at noon and midnight in 25 of 68 comparisons at \$1,000.

As a further descriptive check, we cross-tabulated the 1 p.m. and midnight results. For 14 of 69 cases the noon leader was also lowest at both 1 p.m. and midnight. It matched only at 1 p.m. in 19, only at midnight in 12, and at neither time in 24. We cannot observe what happened in between.

| Company | AAPL | AMZN | GOOGL | META | MSFT | NVDA | TSLA |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Same at midnight, \$1,000 | 7/10 | 5/10 | 2/10 | 2/10 | 2/9 | 4/10 | 4/10 |

The share of matches at midnight was 37.7%. Omitting one company at a time gives 32.2% to 40.7%. Omitting one starting date gives 33.9% to 41.9%. As a reference, a uniform draw from the contracts with a noon price would match the midnight low 16.8% of the time on average. For a tie among `k` noon leaders we draw `k` contracts without replacement and count any match. A contract with no later price cannot match then.

The companies and dates repeat. The comparison hours can overlap. The seven companies were selected for good coverage and these short samples cannot establish a typical rate for other stocks, dates or venues. We make no statistical or trading claims from the random reference.

### Checking prices with the sell side

Sometimes a sell quote exceeded the buy quote for the same contract, amount and hour. We checked for a sell quote more than 0.5% above the buy quote at either end. No contract met this condition, so the filter removed nothing. Excluding contracts at both ends for any crossing, however small, still gives 26 matches, but Nvidia changes from different to same on December 10 and from same to different on December 17. The median gap becomes 2.26 bp, and 11 comparisons exceed 0.1%. A missing sell quote alone never disqualifies a buy.

## Reproduce the results

Download the CSV and both Python files into the same folder and run the following there with Python 3.9 or later. No account, network or extra package is required.

```sh
python3 -B reproduce.py
python3 -B -m unittest -v
```

The [CSV](feel-noon-midnight-stock-quotes-2026-12.csv) has 1,260 rows. Group by `start_date_ny`, `ticker` and `order_usd`. Each group has six `contract_slot` numbers. A number identifies the same contract across the four hours and three amounts for **one company and starting date only**. Slot numbers are local. When a noon hour repeats across two groups, its values can still be matched across days.

* The prefixes `noon`, `next_hour`, `midnight` and `next_noon` give the four intervals.
* Each `_bp` value gives the buy price's excess over the lowest observed buy price **in that hour and group** in basis points. A zero is an observed minimum. A blank is a missing buy. The file contains derived comparisons, without underlying prices or issuer labels.
* Each `_sell_flag` is blank if the buy is absent. Zero means no higher sell was observed, including when a sell is missing. One means the sell was higher by at most 0.5% of the buy. Two would mean it was higher by more.
* When comparing a narrower set of contracts, the new minimum may exceed zero in the file. With excesses `x` and `m` for the chosen quote and the new minimum, compute `10,000 × (x − m) / (10,000 + m)`. We checked that rounding to eight decimal places in bp preserved the classifications and thresholds against the original data.

The output includes seven sets of comparisons. `observed` uses each hour's quoted contracts. `both` keeps those quoted at both ends. `four` and `six` require at least three and exactly six contracts respectively across all four hours. `all_sizes` also requires the same contracts at all three amounts. `large_cross` and `any_cross` apply the sell checks above to the original panel.

Some next-noon observations also serve as the next day's starting point. Counting each company, contract, hour and amount just once gives 33 distinct hourly intervals, 42 contracts and 4,158 possible buy prices. We observed 3,943, comprising 1,362 at \$1,000, 1,341 at \$10,000 and 1,240 at \$100,000. The script checks repeated observations and reports the totals, all 63 comparisons of amount, hour and coverage rule, the company and date breakdowns and the 70 primary cases.

### Suggested citation

Feel.cash (2026). *Did the same token have the lowest buy quote at noon and midnight?* [Data and calculations](https://github.com/gonzaloreciog/feel-tokenized-stock-quotes/tree/v2026.12-midnight/midnight). December 28.

Feel.cash offers trading in some of these tokens and earns fees. We used AI to help prepare the analysis, code and text. [Report a data issue](https://docs.feel.cash/more/status-and-support#report-a-data-error).
